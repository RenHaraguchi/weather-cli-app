# weather-cli-app

勉強用に作った天気アプリです。Flask + boto3 で、取得した天気データを S3 に保存します。

## 使い方
```
pip install -r requirements.txt
python app.py
```
`.env` に AWS のキーを入れておいてください（S3 に保存するのに使います）。

## TODO
- [ ] テストを書く
- [ ] デプロイ方法を調べる
