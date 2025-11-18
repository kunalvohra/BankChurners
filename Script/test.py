#!/usr/bin/env python
# coding: utf-8

import requests


url = 'http://localhost:9696/predict'

customer = {
 'job': 'blue-collar',
  'marital': 'married',
  'education': 'basic.6y',
  'default': 'unknown',
  'contact': 'cellular',
  'month': 'may',
  'poutcome': 'nonexistent',
  'age': 30,
  'duration': 1000,
  'campaign': 1,
  'pdays': 999,
  'previous': 0,
  'emp_var_rate': -1.8,
  'cons_price_idx': 92.893,
  'cons_conf_idx': -46.2,
  'euribor3m': 1.299,
  'nr_employed': 5099.1
}

# 'product_subscription_probability ': float(y_pred),
# 'product_subscription': bool(product_subscription)
response = requests.post(url, json=customer).json()
print(response)

# if response['product_subscription'] == True:
#     print('sending promo email ')
# else:
#     print('not sending promo email ')