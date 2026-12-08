from itertools import groupby

import pandas as pd
from pandas.core.algorithms import nunique_ints

url = "https://ourworldindata.org/grapher/annual-scholarly-publications-on-artificial-intelligence.csv?v=1&csvType=full&useColumnShortNames=false"

df = pd.read_csv(
    url,
    storage_options={
        "User-Agent": "Our World In Data data fetch/1.0"
    }
)

print("Dataset loaded successfully!")

print("\n First 5 records")
print(df.head())

print("\nDataset dimensions:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nparticular columns:")
print(df["Code"])

print("\n Years")
print(df[df["Year"]>=2020])

print("Entity is India")
print(df[df["Entity"]== "India"])

print("Display only Entity and AI scholarly publications column")


print(df[(df["Year"] >= 2020) & (df["Entity"] == "India")])

print("Sorting")
print(df.sort_values(
    by="AI scholarly publications - Field: All",
    ascending=False
))
print(df.sort_values(
    by="AI scholarly publications - Field: All",
    ascending=True
))
print(df.sort_values(by="Year", ascending=False))
print("Grp by")
print(df.groupby("Entity")["AI scholarly publications - Field: All"].sum().sort_values(ascending=False))
print("Avg mean")
print(df.groupby("Entity")[
    "AI scholarly publications - Field: All"
].mean())

print("MAX")
print(df.groupby("Entity")["AI scholarly publications - Field: All"].max())


print("Grpby 2 cols")
print(df.groupby(["Entity", "Year"])[
    "AI scholarly publications - Field: All"
].sum())

print("test run\n")
grouped_df = df.groupby(["Entity", "Year"])[
    "AI scholarly publications - Field: All"
].sum()

print("its->",grouped_df.head())
print("non-indexed->\n", grouped_df.index)
print("New index is ->\n", grouped_df.reset_index())

print("Agg for this is\n ->", df.groupby(["Entity"])[
    "AI scholarly publications - Field: All"
].agg(["sum", "mean", "max", "min"]))

print("printing grp nd filter cmd", df.groupby("Entity").filter(
    lambda x: x["AI scholarly publications - Field: All"].sum() > 5000
))
print("Codes\n",(df["Code"].unique()[:20]))

country_codes = {
    "AFG": "Afghanistan",
    "ALB": "Albania",
    "DZA": "Algeria",
    "AUS": "Australia",
    "OWID_AFR": "Africa",
    "OWID_ASI": "Asia"
}

df["Country_Name"] = df["Code"].map(country_codes)
print("Mapped & used here\n ",df[["Code", "Country_Name"]].head(25))

df["Publications_Doubled"] = df[
    "AI scholarly publications - Field: All"
].apply(lambda x: x * 2)
print("Doubled Publication \n",df["Publications_Doubled"])

df["Publication_Category"] = df[
    "AI scholarly publications - Field: All"
].apply(
    lambda x: "Very High" if x > 5000 else "Normal"
)
print(df["Publication_Category"].head(25))

print("null values\n",df.isnull().sum())
print(df[df["Code"].isnull()].head(10))

print("\n Original dataset columns:")
print(df.columns)

print("\nMissing Code records:")
print(df[df["Code"].isnull()]["Entity"].value_counts())

print("\nTotal unique entities:")
print(df["Entity"].nunique())

print("\nMissing values analysis")

print("Total missing values:\n ")
print(df.isnull().sum())

print("\nMissing values in Code:")
print(df["Code"].isnull().sum())

print("\nMissing values in Country_Name:")
print(df["Country_Name"].isnull().sum())

print("Using Fillna()\n")
df["Code_Display"] = df["Code"].fillna("Not applicable")
print(df[["Entity", "Code", "Code_Display"]].head(30))

print("\nDuplicate records:")
print(df.duplicated().sum())

print("\nDisplaying duplicate records:")
print(df[df.duplicated()])

print("duplicate values in Entity & Year\n",df.duplicated(subset=["Entity", "Year"]).sum())

print("3 in one data of Year  is\n ->", df.groupby(["Year"])[
    "AI scholarly publications - Field: All"
].agg(["min", "max", "nunique"]))

print("Sum across all entities  is\n ->", df.groupby(["Year"])[
    "AI scholarly publications - Field: All"
].agg(["sum"]))

print("World col analysis \n",df[df["Entity"] == "World"][["Entity", "Year", "AI scholarly publications - Field: All"]])

world_df = df[df["Entity"] == "World"][["Entity", "Year", "AI scholarly publications - Field: All"]]
print(world_df)

print("\n average annual number of global AI scholarly publications across 2016–2024.",world_df["AI scholarly publications - Field: All"].mean())

print("\n 2016 filter", world_df[world_df["Year"] == 2016])

print(" Filer of 2016 with AI Publ Col \n", world_df[world_df["Year"] == 2016][["AI scholarly publications - Field: All"]])
print(" Filer of 2024 with AI Publ Col \n", world_df[world_df["Year"] == 2024][["AI scholarly publications - Field: All"]])

publications_2016 = world_df[world_df["Year"] == 2016][["AI scholarly publications - Field: All"]].iloc[0, 0]
publications_2024 = world_df[world_df["Year"] == 2024][["AI scholarly publications - Field: All"]].iloc[0, 0]
print("\n publications_2024=", publications_2024)
print("\n publications_2016=", publications_2016)

percentage_value = ((publications_2024 - publications_2016) / publications_2016) * 100
print("Percentage growth:", percentage_value)

df_2024 = df[df["Year"] == 2024]
df_2016 = df[df["Year"] == 2016]
print("\n 2024 Pubs", df_2024.head(5))
print("\n unique value",df_2024["Entity"].unique())
print("\n isnull value",df_2024["Code"])
print("Missing values in 2024\n",df_2024["Code"].isnull().sum())
print("Missing values in 2016\n",df_2016["Code"].isnull().sum())

missing_codes_2016 = df_2016[df_2016["Code"].isnull()]
print(missing_codes_2016)

missing_codes_2024 = df_2024[df_2024["Code"].isnull()]
print(missing_codes_2024)

countries_2024 = df_2024[df_2024["Entity"] != "World"]
print("\n countries_2024", countries_2024)

print("\n starts with code ",df_2024["Code"].str.startswith("OWID_", na=False))
print("Result\n ", df_2024[df_2024["Code"].str.startswith("OWID_", na=False)])

aggregate_mask = (
    df_2024["Code"].isnull()
    |
    (
        df_2024["Code"].str.startswith("OWID_", na=False)
        & (df_2024["Entity"] != "Kosovo")
    )
)
print("aggrate mask", df_2024[aggregate_mask][["Entity", "Code"]])

countries_2024= df_2024[~aggregate_mask]
print("countries_2024\n", countries_2024[["Entity", "Code"]])
print("Total countries:\n", len(countries_2024))

a= countries_2024.sort_values(
    by="AI scholarly publications - Field: All",
    ascending=False)
print("\n value of A",a.head(10))
print("Col Selection \n",df[["Entity","Year","AI scholarly publications - Field: All"]])
print("Top 10 countries:\n",a.head(10)[["Entity", "Year", "AI scholarly publications - Field: All"]])

top_10 = a.head(10)[
    ["Entity", "Year", "AI scholarly publications - Field: All"]
]
print("Top 10 countries in 2024:\n", top_10)

total_publications_2024 = countries_2024["AI scholarly publications - Field: All"].sum()
print("Total publications across 181 country records:", total_publications_2024)

top_10["Contribution_Percentage"] = (
    top_10["AI scholarly publications - Field: All"]
    / total_publications_2024
) * 100
print("Top 10 are \n", top_10)

top_10_contribution = top_10["Contribution_Percentage"].sum()
print("Top 10 combined contribution:\n", top_10_contribution)

top_3_contribution = top_10["Contribution_Percentage"].head(3).sum()
print("Top 3 combined contribution:\n", top_3_contribution)

highest_publications = top_10["AI scholarly publications - Field: All"].max()

print("Highest publication count:\n", highest_publications)

data_2023 = 407135
data_2024 = 423018
growth = data_2024 - data_2023
growth_percentage = (growth / data_2023) * 100
print("Absolute growth:", growth,"Growth% is", growth_percentage)

world_df = world_df.sort_values(by="Year")
print("Sorted Value",
    world_df[
        ["Year", "AI scholarly publications - Field: All"]
    ]
)

world_df["YoY_Growth_Percentage"] = (
    world_df["AI scholarly publications - Field: All"].pct_change() * 100
)
print("YoY_Growth_Percentage",
    world_df[
        ["Year", "AI scholarly publications - Field: All", "YoY_Growth_Percentage"]
    ]
)
print("max value is  \n", world_df["YoY_Growth_Percentage"].max())

highest_growth = world_df.sort_values(
    by="YoY_Growth_Percentage",
    ascending=False
)
print("\n Highest Gwth", highest_growth[
    ["Year", "YoY_Growth_Percentage"]
].head(3))

comparison_countries = ["India", "China", "United States"]
comparison_df = df[
    df["Entity"].isin(comparison_countries)
]
print("comparison df",
    comparison_df[
        ["Entity", "Year", "AI scholarly publications - Field: All"]
    ].sort_values(by=["Year", "Entity"])
)

india_df = comparison_df[
    (comparison_df["Entity"] == "India")
    &
    (comparison_df["Year"] >= 2016)
    &
    (comparison_df["Year"] <= 2024)
]

print("india results \n ",india_df)

india_2016 = india_df[
    india_df["Year"] == 2016
]["AI scholarly publications - Field: All"].iloc[0]

india_2024 = india_df[
    india_df["Year"] == 2024
]["AI scholarly publications - Field: All"].iloc[0]
india_growth = ((india_2024 - india_2016) / india_2016) * 100
print(f"India's publication growth (2016–2024): {india_growth:.2f}%")

china_df = comparison_df[
    (comparison_df["Entity"] == "China")
    &
    (comparison_df["Year"] >= 2016)
    &
    (comparison_df["Year"] <= 2024)
]
print("China results:\n", china_df)

china_2016 = china_df[
    china_df["Year"] == 2016
]["AI scholarly publications - Field: All"].iloc[0]

china_2024 = china_df[
    china_df["Year"] == 2024
]["AI scholarly publications - Field: All"].iloc[0]
china_growth = ((china_2024 - china_2016) / china_2016) * 100
print(f"China's publication growth (2016–2024): {china_growth:.2f}%")


usa_df = comparison_df[
    (comparison_df["Entity"] == "United States")
    &
    (comparison_df["Year"] >= 2016)
    &
    (comparison_df["Year"] <= 2024)
]

print("USA results:\n", usa_df)

usa_2016 = usa_df[
    usa_df["Year"] == 2016
]["AI scholarly publications - Field: All"].iloc[0]

usa_2024 = usa_df[
    usa_df["Year"] == 2024
]["AI scholarly publications - Field: All"].iloc[0]

usa_growth = ((usa_2024 - usa_2016) / usa_2016) * 100

print(f"USA's publication growth (2016–2024): {usa_growth:.2f}%")

print("\n Yearwise growth",china_2016,china_2024,usa_2016,usa_2024,india_2016,india_2024)
print("\n  total growth %",china_growth,usa_growth,india_growth)

country_data = {
    "Country": ["China", "India", "United States"],
    "Publications_2016": [china_2016, india_2016, usa_2016],
    "Publications_2024": [china_2024, india_2024, usa_2024],
    "Growth_Percentage": [china_growth, india_growth, usa_growth]
}
country_comparison = pd.DataFrame(country_data)
print(country_comparison.round(2))

country_comparison.sort_values(
    by="Growth_Percentage",
    ascending=False
)
fastest_country = country_comparison.sort_values(
    by="Growth_Percentage",
    ascending=False
).head(1)

print("\n fastest_country",fastest_country)


top_2_growth = country_comparison.sort_values(
    by="Growth_Percentage",
    ascending=False
)
print("Top 2\n", top_2_growth.head(2))

top_10 = top_10.sort_values(
    by="Contribution_Percentage",
    ascending=False
)

print("Top 10", top_10[[
    "Entity",
    "AI scholarly publications - Field: All",
    "Contribution_Percentage"
]])

top_10.to_csv(
    "AI_Top_10_Countries_2024.csv",
    index=False
)

sql_export = df[
    [
        "Entity",
        "Code",
        "Year",
        "AI scholarly publications - Field: All"
    ]
].copy()
sql_export.to_csv(
    "AI_Cleaned_Full_Dataset.csv",
    index=False
)