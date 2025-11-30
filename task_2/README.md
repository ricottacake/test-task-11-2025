---
title: Approach description

---

# Model description
I started building the model with a linear regression / KNN using PCA, but this approach didn't yield results. Then I switched to trees and here the model gave good results with an RMSE of about 0.01. Then I decided to analyze the contribution of each feature to the final prediction. I got the following results:

![alt text](<image1.png>)

As you can see the contribution of all features is approximately the same (about zero), except for features '6' and '7' which I paid attention to during the EDA analysis. Next, I visually compared the target and '6', '7' columns:

![alt text](image2.png)

and intuitively understood that the target is the square of column '6' plus column '7'.

# Results
**RMSE**: 0.00
Tested on train dataset.

# How to run on your data?
To make a prediction for your data use next command:
```python
python predict.py your_dataset.csv
```
Result will be saved in *prediction.csv* file, file with only one column, without header and index. If in input file persist target column you also see in console RMSE value.