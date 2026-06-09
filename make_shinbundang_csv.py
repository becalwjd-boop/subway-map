import pandas as pd
import glob

YEAR_MONTH = "202604"
files = glob.glob("data/*.xls")

all_rows = []

for file in files:
    print("처리 중:", file)

    df = pd.read_excel(file, header=None)

    month_row = df.iloc[2].ffill()
    item_row = df.iloc[3]

    ride_col = None
    alight_col = None

    for col in df.columns:
        month = str(month_row[col]).strip()
        item = str(item_row[col]).strip()

        if month == "4월" and "승차인원" in item:
            ride_col = col
        if month == "4월" and "하차인원" in item:
            alight_col = col

    print("4월 승차 컬럼:", ride_col)
    print("4월 하차 컬럼:", alight_col)

    for _, row in df.iterrows():
        values = [str(v).strip() for v in row.values]

        if "신분당선" not in values:
            continue

        line_col = values.index("신분당선")
        station = row[line_col - 1]

        ride = row[ride_col]
        alight = row[alight_col]

        if pd.isna(station) or pd.isna(ride) or pd.isna(alight):
            continue

        station_name = str(station).replace("역", "").strip()

        all_rows.append({
            "사용일자": YEAR_MONTH,
            "노선명": "신분당선",
            "역명": station_name,
            "승차총승객수": int(ride),
            "하차총승객수": int(alight),
            "등록일자": ""
        })

result = pd.DataFrame(all_rows)

result.to_csv(
    "data/shinbundang_latest.csv",
    index=False,
    encoding="utf-8-sig"
)

print("완료: data/shinbundang_202604.csv 생성")
print(result)


seoul_df = pd.read_csv(
    "data/CARD_SUBWAY_MONTH_latest.csv",
    encoding="utf-8"
)

seoul_df.columns = [
    "노선명",
    "역명",
    "승차총승객수",
    "하차총승객수",
    "사용일자",
    "등록일자"
]

seoul_df = seoul_df[[
    "사용일자",
    "노선명",
    "역명",
    "승차총승객수",
    "하차총승객수",
    "등록일자"
]]

shin_df = pd.read_csv(
    "data/shinbundang_latest.csv",
    encoding="utf-8-sig"
)

shin_df = shin_df[[
    "사용일자",
    "노선명",
    "역명",
    "승차총승객수",
    "하차총승객수",
    "등록일자"
]]

merged_df = pd.concat([seoul_df, shin_df], ignore_index=True)

merged_df.to_csv(
    "data/subway_all_latest.csv",
    index=False,
    encoding="utf-8-sig"
)

print("완료: data/subway_all_202604.csv 생성")
print("총 행 수:", len(merged_df))