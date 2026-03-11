import pandas as pd
import matplotlib.pyplot as plt

tesla_df = pd.read_csv("Goole_Trend_Data\TESLA Search Trend vs Price.csv")
# print(tesla_df.shape)
print(tesla_df.columns)
# print(tesla_df.describe())
# print(tesla_df['TSLA_WEB_SEARCH'].max())
# print(tesla_df['TSLA_WEB_SEARCH'].min())
# print(tesla_df.isna())
# print(tesla_df.isna().values.any())
# print(tesla_df['MONTH'].dtypes)
# print(type(tesla_df.MONTH[0]))
# print(tesla_df.MONTH[0])
tesla_df.MONTH = pd.to_datetime(tesla_df['MONTH'])
# print(type(tesla_df.MONTH[0]))
# print(tesla_df.MONTH[0])
# plt.plot(tesla_df.TSLA_WEB_SEARCH, tesla_df.TSLA_USD_CLOSE)
ax1 = plt.gca()
ax2 = ax1.twinx()

ax1.set_ylabel("TSLA_WEB_SEARCH", color='orange')
ax2.set_ylabel("TSLA_USD_CLOSE", color='red')

ax1.plot(tesla_df.MONTH, tesla_df.TSLA_WEB_SEARCH, color='orange')
ax2.plot(tesla_df.MONTH, tesla_df.TSLA_USD_CLOSE, color='red')

plt.show()




BST_df = pd.read_csv("Goole_Trend_Data\Bitcoin Search Trend.csv")
# print(BST_df.shape)
# print(BST_df.columns)
# print(BST_df.describe())
# print(BST_df.isna())
# print(BST_df.isna().values.any())
# print(BST_df['MONTH'].dtypes)
# print(type(BST_df.MONTH[0]))
BST_df.MONTH = pd.to_datetime(BST_df['MONTH'])
# print(type(BST_df.MONTH[0]))

DBP_df = pd.read_csv("Goole_Trend_Data\Daily Bitcoin Price.csv")
# print(DBP_df.shape)
# print(DBP_df.columns)
# print(DBP_df.describe())
# print(DBP_df.isna())
# print(DBP_df.isna().values.any())
# print(DBP_df.isna().values.sum())
# print(DBP_df[DBP_df.CLOSE.isna()])
DBP_df.dropna(inplace=True)
# print(DBP_df.isna().values.any())
# print(DBP_df['DATE'].dtypes)
# print(type(DBP_df.DATE[0]))
DBP_df.DATE = pd.to_datetime(DBP_df['DATE'])
# print(type(DBP_df.DATE[0]))
DBP_Monthly_df = DBP_df.resample('ME', on='DATE').last()
# print(DBP_Monthly_df)




UE_benefit_search = pd.read_csv("Goole_Trend_Data/UE Benefits Search vs UE Rate 2004-19.csv")
# print(UE_benefit_search.shape)
# print(UE_benefit_search.columns)
# print(UE_benefit_search.describe())
# print(UE_benefit_search.isna())
# print(UE_benefit_search.isna().values.any())
# print(UE_benefit_search['MONTH'].dtypes)
# print(type(UE_benefit_search.MONTH[0]))
UE_benefit_search.MONTH = pd.to_datetime(UE_benefit_search['MONTH'])
# print(type(UE_benefit_search.MONTH[0]))

# print(tesla_df.shape)