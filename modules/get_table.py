from .config import service_sheets

def get_table(id, range_name):
    sheet = service_sheets.spreadsheets()
    result = (
        sheet.values()
        .get(spreadsheetId=id, range=range_name)
        .execute()
    )
    values = result.get("values", [])
    print(values)