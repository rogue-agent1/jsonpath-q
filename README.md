# jsonpath-q
Simple JSONPath query tool. Zero dependencies.
## Usage
```
cat data.json | python3 jsonpath_q.py "$.users[0].name"
python3 jsonpath_q.py "$.items[*].id" data.json
```
