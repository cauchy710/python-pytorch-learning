import pandas as pd

data={'run_id':['R01','R02','R03'],
      'model':['MLP','MLP','MLP'],
      'lr':[0.01,0.001,0.005],
      'seed':[42,42,100]
      }

runs=pd.DataFrame(data,index=['R01','R02','R03'])
print(runs)

print(type(runs))

print(runs.shape)
print(list(runs.index))
print(list(runs.columns))

#练习2
lr_series=runs['lr']

lr_frame=runs[['lr']]
print(lr_series)
print(lr_frame)
print(type(lr_series),lr_series.shape)
print(type(lr_frame),lr_frame.shape)
print(lr_series.max())
print(lr_series.min())
print(lr_series.mean())


# 练习3
data2={'sample_id':['S01','S02','S03','S04'],
      'task':['math','code','math','reasoning'],
'score':[85,92,78,96]       }
evals=pd.DataFrame(data2,index=[10,20,30,40])

scores=evals['score']
print(scores.mean())
print(scores.max())

print(scores) #保留行索引

