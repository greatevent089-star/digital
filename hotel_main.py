"""hotel_main.py

CLI entry point:
- Reads hotel URLs from an Excel/CSV file
- Scrapes hotel overview, meeting rooms, and guest rooms
- Writes results into a structured Excel workbook (multiple sheets)

Usage examples:
  python hotel_main.py -i hotels.xlsx -o hotel_data.xlsx
  python hotel_main.py -i hotels.xlsx -o hotel_data.xlsx --url-column "Hotel URL"
  python hotel_main.py -i hotels.xlsx -o hotel_data.xlsx --resume
"""

import argparse
import logging
import os
import random
import sys
import time
from typing import Dict, List, Optional, Set

import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

import hotel_config
from hotel_scrapers import get_scraper_for_url


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)


HEADER_FILL = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
HEADER_FONT = Font(bold=True, color='FFFFFF')
HEADER_ALIGNMENT = Alignment(horizontal='center', vertical='center', wrap_text=True)


def read_hotel_urls(input_file: str, url_column: Optional[str] = None, sheet_name: Optional[str] = None) -> List[str]:
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Input file not found: {input_file}")

    ext = os.path.splitext(input_file)[1].lower()
    if ext in ['.xlsx', '.xls']:
        df = pd.read_excel(input_file, sheet_name=sheet_name or 0)
    elif ext == '.csv':
        df = pd.read_csv(input_file)
    else:
        raise ValueError(f"Unsupported file format: {ext}. Use .xlsx, .xls, or .csv")

    if df.empty:
        return []

    if url_column:
        if url_column not in df.columns:
            raise ValueError(f"Column '{url_column}' not found. Available columns: {list(df.columns)}")
        url_col = url_column
    else:
        url_col = None
        for col in df.columns:
            if 'url' in str(col).lower() or 'link' in str(col).lower():
                url_col = col
                break
        if url_col is None:
            url_col = df.columns[0]
            logger.warning(f"URL column not specified. Using first column: {url_col}")

    urls_raw = df[url_col].dropna().astype(str).tolist()

    urls: List[str] = []
    for u in urls_raw:
        u = u.strip()
        if not u:
            continue
        if not (u.startswith('http://') or u.startswith('https://')):
            logger.warning(f"Skipping invalid URL: {u}")
            continue
        urls.append(u)

    # De-dupe while preserving order
    urls = list(dict.fromkeys(urls))
    return urls


class ExcelResultWriter:
    def __init__(self, output_file: str):
        self.output_file = output_file
        self.wb = self._load_or_create_workbook(output_file)

        self.ws_overview = self._ensure_sheet(hotel_config.SHEET_HOTEL_OVERVIEW)
        self.ws_meeting = self._ensure_sheet(hotel_config.SHEET_MEETING_ROOMS)
        self.ws_guest = self._ensure_sheet(hotel_config.SHEET_GUEST_ROOMS)

        self._ensure_header(self.ws_overview, hotel_config.HOTEL_OVERVIEW_FIELDS)
        self._ensure_header(self.ws_meeting, hotel_config.MEETING_ROOM_FIELDS)
        self._ensure_header(self.ws_guest, hotel_config.GUEST_ROOM_FIELDS)

    def _load_or_create_workbook(self, path: str) -> Workbook:
        if os.path.exists(path):
            return load_workbook(path)

        wb = Workbook()
        if 'Sheet' in wb.sheetnames:
            wb.remove(wb['Sheet'])
        return wb

    def _ensure_sheet(self, name: str):
        if name in self.wb.sheetnames:
            return self.wb[name]
        return self.wb.create_sheet(name)

    def _ensure_header(self, ws, fields: List[str]):
        if ws.max_row >= 1 and ws.max_column >= 1 and ws.cell(row=1, column=1).value:
            return

        for col_idx, field in enumerate(fields, start=1):
            cell = ws.cell(row=1, column=col_idx, value=field)
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.alignment = HEADER_ALIGNMENT

    def save(self):
        self.wb.save(self.output_file)

    def close(self):
        try:
            self.wb.close()
        except Exception:
            pass

    def _find_row_by_value(self, ws, col_idx: int, value: str) -> Optional[int]:
        if not value:
            return None
        value_norm = str(value).strip()
        for row in range(2, ws.max_row + 1):
            cell_val = ws.cell(row=row, column=col_idx).value
            if str(cell_val or '').strip() == value_norm:
                return row
        return None

    def upsert_overview(self, record: Dict):
        url = str(record.get('url') or '').strip()
        url_col = hotel_config.HOTEL_OVERVIEW_FIELDS.index('url') + 1
        row_idx = self._find_row_by_value(self.ws_overview, url_col, url)

        if row_idx is None:
            row_idx = self.ws_overview.max_row + 1

        for col_idx, field in enumerate(hotel_config.HOTEL_OVERVIEW_FIELDS, start=1):
            val = record.get(field, 'N/A')
            self.ws_overview.cell(row=row_idx, column=col_idx, value=val)

    def replace_meeting_rooms(self, hotel_url: str, rows: List[Dict]):
        self._replace_rows_by_key(
            ws=self.ws_meeting,
            key_field='hotel_url',
            key_value=hotel_url,
            fields=hotel_config.MEETING_ROOM_FIELDS,
            new_rows=rows,
        )

    def replace_guest_rooms(self, hotel_url: str, rows: List[Dict]):
        self._replace_rows_by_key(
            ws=self.ws_guest,
            key_field='hotel_url',
            key_value=hotel_url,
            fields=hotel_config.GUEST_ROOM_FIELDS,
            new_rows=rows,
        )

    def _replace_rows_by_key(self, ws, key_field: str, key_value: str, fields: List[str], new_rows: List[Dict]):
        key_col_idx = fields.index(key_field) + 1

        # Delete existing rows for that hotel (iterate backwards)
        for row_idx in range(ws.max_row, 1, -1):
            cell_val = ws.cell(row=row_idx, column=key_col_idx).value
            if str(cell_val or '').strip() == str(key_value or '').strip():
                ws.delete_rows(row_idx, 1)

        # Append new
        for row in new_rows:
            append_idx = ws.max_row + 1
            for col_idx, field in enumerate(fields, start=1):
                ws.cell(row=append_idx, column=col_idx, value=row.get(field, 'N/A'))

    def get_successful_urls(self) -> Set[str]:
        urls: Set[str] = set()
        url_col = hotel_config.HOTEL_OVERVIEW_FIELDS.index('url') + 1
        status_col = hotel_config.HOTEL_OVERVIEW_FIELDS.index('scrape_status') + 1
        for row in range(2, self.ws_overview.max_row + 1):
            url = str(self.ws_overview.cell(row=row, column=url_col).value or '').strip()
            status = str(self.ws_overview.cell(row=row, column=status_col).value or '').strip().upper()
            if url and status == 'SUCCESS':
                urls.add(url)
        return urls


def scrape_hotels(
    urls: List[str],
    output_file: str,
    headless: bool,
    resume: bool,
    max_hotels: Optional[int] = None,
):
    writer = ExcelResultWriter(output_file)
    try:
        already_success = writer.get_successful_urls() if resume else set()

        urls_to_process = [u for u in urls if u not in already_success]
        if max_hotels is not None:
            urls_to_process = urls_to_process[:max_hotels]

        total = len(urls_to_process)
        logger.info(f"Hotels in input: {len(urls)} | To process: {total} | Resume: {resume}")

        print("\n" + "=" * 70)
        print("HOTEL PROFILE SCRAPING")
        print("=" * 70)
        print(f"Input URLs: {len(urls)}")
        print(f"Hotels to process: {total}")
        print(f"Output: {output_file}")
        print("=" * 70 + "\n")

        success_count = 0
        fail_count = 0
        meeting_total = 0
        guest_total = 0

        for idx, url in enumerate(urls_to_process, start=1):
            print(f"[{idx}/{total}] Scraping: {url}")
            logger.info(f"[{idx}/{total}] Scraping: {url}")

            scraper = get_scraper_for_url(url, headless=headless)
            result = scraper.scrape(url)

            writer.upsert_overview(result.overview)
            writer.replace_meeting_rooms(url, result.meeting_rooms)
            writer.replace_guest_rooms(url, result.guest_rooms)
            writer.save()

            status = str(result.overview.get('scrape_status', 'UNKNOWN')).upper()
            hotel_name = result.overview.get('hotel_name', 'N/A')
            print(f"  Status: {status} | Hotel: {hotel_name}")
            print(f"  Meeting rooms: {len(result.meeting_rooms)} | Guest rooms: {len(result.guest_rooms)}")

            meeting_total += len(result.meeting_rooms)
            guest_total += len(result.guest_rooms)

            if status == 'SUCCESS':
                success_count += 1
            else:
                fail_count += 1

            if idx % 5 == 0:
                print(f"\n--- Progress: {idx}/{total} | success={success_count} | failed={fail_count} ---\n")

            if idx < total:
                time.sleep(random.uniform(hotel_config.MIN_DELAY, hotel_config.MAX_DELAY))

        print("\n" + "=" * 70)
        print("SCRAPING COMPLETE - SUMMARY")
        print("=" * 70)
        print(f"Hotels processed this run: {total}")
        print(f"Successful: {success_count}")
        print(f"Failed: {fail_count}")
        print(f"Meeting rooms extracted this run: {meeting_total}")
        print(f"Guest rooms extracted this run: {guest_total}")
        print(f"Output file: {output_file}")
        print("=" * 70 + "\n")

    finally:
        writer.close()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description='Scrape detailed hotel profile information from URLs in an Excel/CSV file.',
    )

    parser.add_argument(
        '-i', '--input',
        default=hotel_config.DEFAULT_INPUT_FILE,
        help=f'Input Excel/CSV file (default: {hotel_config.DEFAULT_INPUT_FILE})',
    )

    parser.add_argument(
        '-o', '--output',
        default=hotel_config.DEFAULT_OUTPUT_FILE,
        help=f'Output Excel file (default: {hotel_config.DEFAULT_OUTPUT_FILE})',
    )

    parser.add_argument(
        '--url-column',
        default=None,
        help='Column name containing hotel URLs (default: auto-detect)',
    )

    parser.add_argument(
        '--sheet',
        default=None,
        help='Excel sheet name to read from (default: first sheet)',
    )

    parser.add_argument(
        '--no-headless',
        action='store_true',
        help='Run Chrome with a visible window',
    )

    parser.add_argument(
        '--resume',
        action='store_true',
        help='Resume by skipping URLs already marked SUCCESS in the output workbook',
    )

    parser.add_argument(
        '--max-hotels',
        type=int,
        default=None,
        help='Limit number of hotels to process (useful for testing)',
    )

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        urls = read_hotel_urls(args.input, url_column=args.url_column, sheet_name=args.sheet)
        if not urls:
            print('No valid URLs found in the input file.')
            sys.exit(1)

        scrape_hotels(
            urls=urls,
            output_file=args.output,
            headless=not args.no_headless,
            resume=args.resume,
            max_hotels=args.max_hotels,
        )

    except KeyboardInterrupt:
        logger.info('Hotel scraping interrupted by user')
        print('\nInterrupted. Partial results may be saved in the output workbook.')
        sys.exit(1)
    except Exception as exc:
        logger.error(f"Fatal error: {exc}", exc_info=True)
        print(f"\nError: {exc}")
        print('Check scraper.log for details.')
        sys.exit(1)


if __name__ == '__main__':
    main()
