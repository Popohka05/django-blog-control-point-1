#!/usr/bin/env python3
import json

with open('db.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for item in data:
    if item['model'] == 'blog.category' and 'name' in item['fields']:
        item['fields']['title'] = item['fields'].pop('name')

with open('db.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print('db.json updated successfully!')
