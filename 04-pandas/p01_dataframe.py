# Pandas 最核心的数据结构：DataFrame
import pandas as pd

data={
    'model':['MCP','CNN','Trasformer'],
    'accuracy':[0.91,0.96,0.98],
    'params':[1000,5000,20000]
}
df=pd.DataFrame(data,index=['A','B','C'])
print(df)

accuracy=df['accuracy']
print(accuracy)
print(type(df))
print(type(accuracy))


# 直接建立Series

loss=pd.Series(
    [0.82,0.51,0.32],
    index=[1,2,3],
    name='train_loss'
)
print(loss)


# 查看形状
print(df.shape)
print(loss.shape)

#查看行列标签
print(df.index)
print(df.columns)

print(list(df.index))
print(list(df.columns))
#对一列进行统计

print(df['accuracy'].max())
print(df['accuracy'].min())
print(df['accuracy'].mean())