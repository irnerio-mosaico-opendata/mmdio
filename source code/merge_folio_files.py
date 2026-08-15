import pandas as pd

file_009 = "Combined_untill_079Folio.xlsx"
file_010 = "codex_081_folios.xlsx"
output_path = "Combined_untill_081Folio.xlsx"

xls_009 = pd.ExcelFile(file_009)
xls_010 = pd.ExcelFile(file_010)

sheets_009 = xls_009.sheet_names
sheets_010 = xls_010.sheet_names

writer = pd.ExcelWriter(output_path)

for sheet_name in set(sheets_009 + sheets_010):
    if sheet_name in sheets_009 and sheet_name in sheets_010:
        df_009 = pd.read_excel(xls_009, sheet_name)
        df_010 = pd.read_excel(xls_010, sheet_name)
        df_combined = pd.concat([df_009, df_010], ignore_index=True)
    elif sheet_name in sheets_009:
        df_combined = pd.read_excel(xls_009, sheet_name)
    else:
        df_combined = pd.read_excel(xls_010, sheet_name)

    df_combined.to_excel(writer, sheet_name=sheet_name, index=False)

writer.close()