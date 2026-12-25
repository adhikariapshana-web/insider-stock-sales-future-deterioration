import json
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from decimal import Decimal, InvalidOperation
from pathlib import Path
import pandas as pd

# VERIFY 29 EXISTING ROWS AGAINST 12 ORIGINAL SEC FORM 4 FILINGS.
# Does not change original data or decide Section 16 eligibility.
BASE = Path(r'C:\Users\ASUS\Downloads\SEC_Insider_2015_2024')
SOURCE = BASE / 'audit_29_foreign_issuer_sales' / 'All_29_Insider_Sale_Rows.csv'
OUT = BASE / 'original_form4_xml_verification'
CACHE = OUT / 'sec_xml_cache'
PREVIOUS_SEC_CACHE = BASE / 'sec_10k_filing_pilot' / 'raw_sec_json'
OUT.mkdir(parents=True, exist_ok=True)
CACHE.mkdir(parents=True, exist_ok=True)

# Verify only the 12 accessions present in the source file.
DELAY_SECONDS = 0.7
RETRIES = 2

email = input('Enter your university email for SEC fair access: ').strip()
if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', email):
    raise ValueError('A valid contact email is required.')
HEADERS = {
    'User-Agent': f'University research Form 4 verification {email}',
    'Accept': 'application/json, application/xml, text/xml, */*',
    'Accept-Encoding': 'identity',
}


def sec_get(url, path):
    if path.exists() and path.stat().st_size:
        return path.read_bytes()
    for attempt in range(RETRIES + 1):
        time.sleep(DELAY_SECONDS)
        try:
            request = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(request, timeout=35) as response:
                content = response.read()
            temporary = path.with_suffix(path.suffix + '.tmp')
            temporary.write_bytes(content)
            temporary.replace(path)
            return content
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429):
                raise RuntimeError(f'SEC blocked or throttled request (HTTP {exc.code}); stop this run')
            if exc.code == 404:
                return None
            if exc.code not in (500, 502, 503, 504):
                raise RuntimeError(f'HTTP {exc.code} at {url}') from exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            if attempt == RETRIES:
                raise RuntimeError(f'Network failure at {url}: {exc}') from exc
        if attempt < RETRIES:
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f'Unable to retrieve {url}')


def strip_namespaces(element):
    for node in element.iter():
        if isinstance(node.tag, str) and '}' in node.tag:
            node.tag = node.tag.rsplit('}', 1)[-1]
    return element


def tag_value(parent, path):
    node = parent.find(path)
    if node is None or node.text is None:
        return ''
    return node.text.strip()


def digits(value):
    s = str(value).strip() if pd.notna(value) else ''
    return re.sub(r'^0+', '', s) or '0' if re.fullmatch(r'\d+', s) else ''


def dec(value):
    try:
        if pd.isna(value):
            return None
        v = str(value).strip().replace(',', '')
        return Decimal(v) if v else None
    except (InvalidOperation, ValueError):
        return None


def normalize_date(value):
    dt = pd.to_datetime(value, errors='coerce')
    return dt.strftime('%Y-%m-%d') if pd.notna(dt) else ''


def extract_ownership_xml(contents):
    try:
        root = strip_namespaces(ET.fromstring(contents))
    except ET.ParseError:
        return None
    if root.tag != 'ownershipDocument':
        found = root.find('.//ownershipDocument')
        if found is None:
            return None
        root = found
    owners = [digits(tag_value(x, './reportingOwnerId/rptOwnerCik'))
              for x in root.findall('./reportingOwner')]
    owners = sorted(set(o for o in owners if o))
    trades = []
    for i, node in enumerate(root.findall('.//nonDerivativeTransaction'), 1):
        trades.append({
            'xml_trade_number': i,
            'date': normalize_date(tag_value(node, './transactionDate/value')),
            'code': tag_value(node, './transactionCoding/transactionCode'),
            'form_type': tag_value(node, './transactionCoding/transactionFormType'),
            'shares': dec(tag_value(node, './transactionAmounts/transactionShares/value')),
            'price': dec(tag_value(node, './transactionAmounts/transactionPricePerShare/value')),
            'acq_disp': tag_value(node, './transactionAmounts/transactionAcquiredDisposedCode/value'),
            'security': tag_value(node, './securityTitle/value'),
        })
    return {
        'issuer': digits(tag_value(root, './issuer/issuerCik')),
        'owners': owners,
        'document_type': tag_value(root, './documentType'),
        'period': normalize_date(tag_value(root, './periodOfReport')),
        'trades': trades,
    }


def access_filing(accession, issuer, owners):
    """Try filer CIK from accession prefix, then owner and issuer as backups."""
    accession_dir = accession.replace('-', '')
    candidates = [accession[:10], *owners, issuer]
    candidate_ciks = []
    for cik in candidates:
        key = digits(cik)
        if key and key not in candidate_ciks:
            candidate_ciks.append(key)
    failures = []
    for cik in candidate_ciks:
        folder = f'https://www.sec.gov/Archives/edgar/data/{cik}/{accession_dir}'
        prefix = f'{accession_dir}_{cik}'
        try:
            data = sec_get(f'{folder}/index.json', CACHE / f'{prefix}_index.json')
            if data is None:
                continue
            listing = json.loads(data.decode('utf-8-sig'))
            names = [item.get('name', '') for item in listing.get('directory', {}).get('item', [])]
            xml_names = [name for name in names if name.lower().endswith('.xml') and '/' not in name]
            # Inspect all XMLs; an index may contain unrelated XML attachments.
            for name in xml_names:
                if not re.fullmatch(r'[A-Za-z0-9._-]+', name):
                    continue
                doc = sec_get(f'{folder}/{name}', CACHE / f'{prefix}_{name}')
                if doc is None:
                    continue
                parsed = extract_ownership_xml(doc)
                if parsed is not None:
                    return parsed, f'{folder}/{name}', ''
            failures.append(f'{folder}: no readable ownership XML')
        except RuntimeError as exc:
            if 'HTTP 403' in str(exc) or 'HTTP 429' in str(exc):
                return None, '', str(exc)
            failures.append(str(exc))
        except (ValueError, OSError, UnicodeError) as exc:
            failures.append(str(exc))
    return None, '', '; '.join(failures) if failures else 'No accession directory found'


def submission_filing_date(issuer_cik, accession):
    """Independently look for filingDate in previously downloaded SEC metadata."""
    padded = str(issuer_cik).zfill(10)
    main_path = PREVIOUS_SEC_CACHE / f'CIK{padded}.json'
    if not main_path.exists():
        return ''
    try:
        main = json.loads(main_path.read_text(encoding='utf-8'))
        sets = [main.get('filings', {}).get('recent', {})]
        for meta in main.get('filings', {}).get('files', []):
            name = meta.get('name', '')
            if name and (PREVIOUS_SEC_CACHE / name).exists():
                sets.append(json.loads((PREVIOUS_SEC_CACHE / name).read_text(encoding='utf-8')))
        for section in sets:
            accessions = section.get('accessionNumber', [])
            if accession in accessions:
                i = accessions.index(accession)
                values = section.get('filingDate', [])
                return normalize_date(values[i]) if i < len(values) else ''
    except (OSError, ValueError, TypeError):
        pass
    return ''


print('\nSTEP 1: Loading original 29 rows...')
if not SOURCE.exists():
    raise FileNotFoundError(SOURCE)
df = pd.read_csv(SOURCE, dtype=str, low_memory=False)
required = ['ACCESSION_NUMBER', 'ISSUERCIK', 'RPTOWNERCIK', 'TRANS_DATE',
            'TRANS_SHARES', 'TRANS_PRICEPERSHARE', 'TRANS_CODE',
            'TRANS_ACQUIRED_DISP_CD', 'FILING_DATE']
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f'Missing expected source columns: {missing}')
print(f'Rows: {len(df)}; distinct accessions: {df.ACCESSION_NUMBER.nunique()}')
if len(df) != 29 or df.ACCESSION_NUMBER.nunique() != 12:
    print('WARNING: Source is different from the prior 29-row/12-filing audit.')

out_rows = []
filing_summaries = []
for number, (accession, rows) in enumerate(df.groupby('ACCESSION_NUMBER', sort=True), 1):
    print(f'[{number}/{df.ACCESSION_NUMBER.nunique()}] {accession}')
    owners = rows['RPTOWNERCIK'].dropna().tolist()
    issuer = rows['ISSUERCIK'].iloc[0]
    doc, url, error = access_filing(accession, issuer, owners)
    form4_date = submission_filing_date(issuer, accession)
    filing_summaries.append({
        'ACCESSION_NUMBER': accession,
        'SOURCE_ROWS': len(rows),
        'XML_AVAILABLE': doc is not None,
        'XML_TRANSACTIONS': len(doc['trades']) if doc else None,
        'XML_URL': url,
        'SEC_FILING_DATE_FROM_SUBMISSIONS': form4_date,
        'DOWNLOAD_OR_PARSE_ERROR': error,
    })
    if not doc:
        for original_index, row in rows.iterrows():
            out_rows.append({'SOURCE_CSV_ROW': original_index + 2,
                'ACCESSION_NUMBER': accession, 'ISSUER_NAME': row.get('ISSUERNAME', ''),
                'STATUS': 'REQUIRES_REVIEW', 'REASON': f'Original ownership XML unavailable: {error}',
                'SEC_XML_URL': '', 'MATCHED_XML_TRANSACTION_NUMBER': '',
                'SEC_FILING_DATE_VERIFIED': False})
        continue

    used = set()
    # Compare independently recorded quantities, prices, dates, and codes.
    # Never consume an XML transaction more than once.
    for original_index, row in rows.iterrows():
        notes = []
        if digits(row.get('ISSUERCIK')) != doc['issuer']:
            notes.append('Issuer CIK differs from original XML')
        if digits(row.get('RPTOWNERCIK')) not in doc['owners']:
            notes.append('Reporting-owner CIK not found in XML')
        if str(row.get('DOCUMENT_TYPE', '4')).strip().upper() != doc['document_type'].upper():
            notes.append('Form document type differs')
        original_filing_date = normalize_date(row.get('FILING_DATE'))
        if form4_date and form4_date != original_filing_date:
            notes.append(f'Filing date differs: XML submission metadata {form4_date}')
        if not form4_date:
            notes.append('Independent SEC filing date not available in cached submission metadata')

        target_date = normalize_date(row.get('TRANS_DATE'))
        target_shares = dec(row.get('TRANS_SHARES'))
        target_price = dec(row.get('TRANS_PRICEPERSHARE'))
        target_code = str(row.get('TRANS_CODE', '')).strip().upper()
        target_ad = str(row.get('TRANS_ACQUIRED_DISP_CD', '')).strip().upper()
        if target_shares is None or target_price is None or not target_date:
            notes.append('Missing source quantity, price, or transaction date')

        # Core fields exact, price tolerance for reported rounding to cents.
        core_matches = []
        full_matches = []
        for trade in doc['trades']:
            if trade['xml_trade_number'] in used:
                continue
            core = (trade['date'] == target_date
                    and trade['code'].upper() == target_code
                    and trade['acq_disp'].upper() == target_ad
                    and trade['shares'] is not None
                    and target_shares is not None
                    and abs(trade['shares'] - target_shares) <= Decimal('0.000001'))
            if core:
                core_matches.append(trade)
                if (trade['price'] is not None and target_price is not None
                        and abs(trade['price'] - target_price) <= Decimal('0.005')):
                    full_matches.append(trade)

        chosen = None
        if len(full_matches) == 1:
            chosen = full_matches[0]
        elif len(full_matches) > 1:
            notes.append('More than one indistinguishable XML transaction: manual allocation required')
        elif core_matches:
            notes.append('Transaction date/code/shares matched but price differs or is missing')
            if len(core_matches) == 1:
                chosen = core_matches[0]
        else:
            notes.append('No unused XML transaction matches date, code, disposition and shares')

        if chosen is not None:
            used.add(chosen['xml_trade_number'])
        if chosen is not None and len(full_matches) == 1 and not notes:
            status = 'VERIFIED'
            reason = 'Issuer, owner, document type, date, code, disposition, shares, price and filing date match'
        elif chosen is not None and len(full_matches) == 1:
            status = 'REQUIRES_REVIEW'
            reason = '; '.join(notes)
        elif core_matches and not full_matches:
            status = 'MISMATCH' if len(core_matches) == 1 else 'REQUIRES_REVIEW'
            reason = '; '.join(notes)
        else:
            status = 'REQUIRES_REVIEW' if len(full_matches) > 1 else 'MISMATCH'
            reason = '; '.join(notes)

        out_rows.append({
            'SOURCE_CSV_ROW': original_index + 2,
            'ACCESSION_NUMBER': accession,
            'ISSUER_NAME': row.get('ISSUERNAME', ''),
            'SOURCE_TRANS_DATE': target_date,
            'SOURCE_SHARES': row.get('TRANS_SHARES', ''),
            'SOURCE_PRICE': row.get('TRANS_PRICEPERSHARE', ''),
            'SOURCE_CODE': target_code,
            'STATUS': status,
            'REASON': reason,
            'SEC_XML_URL': url,
            'MATCHED_XML_TRANSACTION_NUMBER': chosen['xml_trade_number'] if chosen else '',
            'XML_TRANS_DATE': chosen['date'] if chosen else '',
            'XML_SHARES': str(chosen['shares']) if chosen else '',
            'XML_PRICE': str(chosen['price']) if chosen else '',
            'SEC_FILING_DATE_FROM_SUBMISSIONS': form4_date,
            'SEC_FILING_DATE_VERIFIED': bool(form4_date and form4_date == original_filing_date),
            'HISTORICAL_SECTION16_ELIGIBILITY': 'NOT_VERIFIED',
        })

output = pd.DataFrame(out_rows).sort_values('SOURCE_CSV_ROW')
summary = pd.DataFrame(filing_summaries)
if len(output) != len(df) or output['SOURCE_CSV_ROW'].duplicated().any():
    raise RuntimeError('Audit failed: missing or duplicate source row.')
output.to_csv(OUT / 'SEC_Form4_Transaction_Verification.csv', index=False, encoding='utf-8-sig')
summary.to_csv(OUT / 'SEC_Form4_Filing_Download_Status.csv', index=False, encoding='utf-8-sig')
print('\n' + '=' * 65)
print('ORIGINAL FORM 4 VERIFICATION RESULTS')
print('=' * 65)
print('Source rows:', len(df))
print('Unique SEC accessions:', df.ACCESSION_NUMBER.nunique())
print('XML filings retrieved:', int(summary.XML_AVAILABLE.sum()))
print('XML filings unavailable:', int((~summary.XML_AVAILABLE).sum()))
print('\nTransaction statuses:')
print(output.STATUS.value_counts(dropna=False).to_string())
print('\nSaved:', OUT)
print('NOTE: VERIFIED means agreement with SEC records, not Section 16 eligibility.')