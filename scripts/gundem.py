"""Google Trends günlük listesini gundem.json dosyasına yazar."""
import json, urllib.request
import xml.etree.ElementTree as ET

NS = {"ht": "https://trends.google.com/trending/rss"}
veri = {}
for ulke in ["TR", "US", "GB", "DE"]:
    try:
        istek = urllib.request.Request(f"https://trends.google.com/trending/rss?geo={ulke}", headers={"User-Agent": "Mozilla/5.0"})
        kok = ET.fromstring(urllib.request.urlopen(istek, timeout=30).read())
        veri[ulke] = [{"baslik": i.findtext("title", ""), "trafik": i.findtext("ht:approx_traffic", "", NS)} for i in kok.iter("item")][:25]
    except Exception as hata:  # liste alınamazsa site yine yayınlanır
        print(ulke, hata)
        veri[ulke] = []
with open("gundem.json", "w", encoding="utf-8") as f:
    json.dump(veri, f, ensure_ascii=False)
print({k: len(v) for k, v in veri.items()})
