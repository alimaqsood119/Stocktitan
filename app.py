from flask import Flask, render_template, jsonify
import requests
from bs4 import BeautifulSoup
import json
import threading
import time

app = Flask(__name__)

# Shared data for live display
data_list = []

def scraper():
    global data_list
    while True:
        try:
            cookies = {
                '_ga': 'GA1.1.1024406226.1755543157',
                'usprivacy': '1YNY',
                'timeZone': 'Asia/Karachi',
                '_lc2_fpi': '1bb337141aee--01k2z8dgxhzkkkg7hdzz7jw2pn',
                '_lc2_fpi_meta': '%7B%22w%22%3A1755543159729%7D',
                '_lr_env_src_ats': 'false',
                'panoramaId_expiry': '1755629560668',
                '_cc_id': '8397838666dc8e994aad6541cda79d59',
                '_scor_uid': 'f252968ba4b249d9b3e0e78c1a9596ed',
                '__gads': 'ID=a8764394db3189f1:T=1755543166:RT=1755544675:S=ALNI_MZ551bAJcM6SshTmJLo7-tzxxH72Q',
                '__gpi': 'UID=0000125af6d4a8e6:T=1755543166:RT=1755544675:S=ALNI_MZkPyDKV8KITHfLaMvme2Vk30XBUA',
                '__eoi': 'ID=2ab1ccfc5d607c29:T=1755543166:RT=1755544675:S=AA-Afjb06UTUdUmUf9RPHwNZf9iM',
                'locale': 'en-GB',
                '_li_dcdm_c': '.stocktitan.net',
                '_lr_retry_request': 'true',
                'ccuid': '3ea146ed-8f2a-4146-a15a-906b223a8b12',
                '_tfpvi': 'NWZmZTE2YTQtZGFkNS00OGEwLTgzZjMtYTY5Nzc5Y2QxMzMyIzgw',
                'AMZN-Token': 'v2FweLwwQ0lEbk1GaHF1emx0U0VIZGRRT1JCZldhYlFLcHFPa3dCREo2eGpFVmZEUUEwWThGWjJnYXVtcHp0VDZ1cUc1UlN2VkcyNE01dEhTaEVtRFFKTW1BUzlMaDZMZTAvRlQ3bTdkSXg1eFVidjVMaFJRRklyWXRkZVd1SzRoVzR0SmNqWndGbU5QVnQrenhaUkxOVitjMDRDQWdSbFQ3Y1FUQkJGTlpPMHYvUDVsek5EZU5pazFwVkFXWXVNPWJrdgFiaXZ4IDc3KzlDVGhCNzcrOTc3KzlVTysvdmUrL3ZUL3Z2NzA9/w==',
                'token': 's%3AeyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOjEzMzA5OCwidXNlcm5hbWUiOiJ5b3NlZjQ0NDQ0NCIsInByZW1pdW0iOjEsInRpZXIiOjIsInByZW1pdW1FeHBpcmF0aW9uIjoxNzU2MzIwNjg5LCJleHAiOjE3NTYyMzQyODksImlhdCI6MTc1NTYyOTQ4OX0.vkKPA_2CF5mk1n-1w-H01kiAHyPzMO76WRvGlnLsDXk.dUp2ziml6icwTtNqMoX4xfKj1NxA5IrkX4yKeco4ZUQ',
                '_ga_DEVEHQERF5': 'GS2.1.s1755629448$o2$g1$t1755629495$j13$l0$h1091044745',
            }

            headers = {
              'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'referer': 'https://www.stocktitan.net/scanner/momentum?email=yosefkashani%40hotmail.com&password=Yosef1234%40',
        'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
        # 'cookie': '_ga=GA1.1.1024406226.1755543157; usprivacy=1YNY; timeZone=Asia/Karachi; _lc2_fpi=1bb337141aee--01k2z8dgxhzkkkg7hdzz7jw2pn; _lc2_fpi_meta=%7B%22w%22%3A1755543159729%7D; _lr_env_src_ats=false; panoramaId_expiry=1755629560668; _cc_id=8397838666dc8e994aad6541cda79d59; _scor_uid=f252968ba4b249d9b3e0e78c1a9596ed; __gads=ID=a8764394db3189f1:T=1755543166:RT=1755544675:S=ALNI_MZ551bAJcM6SshTmJLo7-tzxxH72Q; __gpi=UID=0000125af6d4a8e6:T=1755543166:RT=1755544675:S=ALNI_MZkPyDKV8KITHfLaMvme2Vk30XBUA; __eoi=ID=2ab1ccfc5d607c29:T=1755543166:RT=1755544675:S=AA-Afjb06UTUdUmUf9RPHwNZf9iM; locale=en-GB; _li_dcdm_c=.stocktitan.net; _lr_retry_request=true; ccuid=3ea146ed-8f2a-4146-a15a-906b223a8b12; _tfpvi=NWZmZTE2YTQtZGFkNS00OGEwLTgzZjMtYTY5Nzc5Y2QxMzMyIzgw; AMZN-Token=v2FweLwwQ0lEbk1GaHF1emx0U0VIZGRRT1JCZldhYlFLcHFPa3dCREo2eGpFVmZEUUEwWThGWjJnYXVtcHp0VDZ1cUc1UlN2VkcyNE01dEhTaEVtRFFKTW1BUzlMaDZMZTAvRlQ3bTdkSXg1eFVidjVMaFJRRklyWXRkZVd1SzRoVzR0SmNqWndGbU5QVnQrenhaUkxOVitjMDRDQWdSbFQ3Y1FUQkJGTlpPMHYvUDVsek5EZU5pazFwVkFXWXVNPWJrdgFiaXZ4IDc3KzlDVGhCNzcrOTc3KzlVTysvdmUrL3ZUL3Z2NzA9/w==; token=s%3AeyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOjEzMzA5OCwidXNlcm5hbWUiOiJ5b3NlZjQ0NDQ0NCIsInByZW1pdW0iOjEsInRpZXIiOjIsInByZW1pdW1FeHBpcmF0aW9uIjoxNzU2MzIwNjg5LCJleHAiOjE3NTYyMzQyODksImlhdCI6MTc1NTYyOTQ4OX0.vkKPA_2CF5mk1n-1w-H01kiAHyPzMO76WRvGlnLsDXk.dUp2ziml6icwTtNqMoX4xfKj1NxA5IrkX4yKeco4ZUQ; _ga_DEVEHQERF5=GS2.1.s1755629448$o2$g1$t1755629495$j13$l0$h1091044745',
    }

            params = {
                'email': 'yosefkashani@hotmail.com',
                'password': 'Yosef1234@',
            }

            response = requests.get(
                'https://www.stocktitan.net/scanner/momentum',
                params=params,
                cookies=cookies,
                headers=headers
            )
            soup = BeautifulSoup(response.text,'lxml')
            tt = soup.find('tbody',{"id":"table-body"}).find_all('tr')

            new_data = []
            for t in tt:
                volume = t.find('td',{"data-column-id":"volume"}).text.strip()
                change = t.find('td',{"data-column-id":"change"}).text.strip()
                price  = t.find('td',{"data-column-id":"price"}).text.strip()
                new_data.append({"Volume": volume, "Change": change, "Price": price})

            data_list = new_data

            # Save JSON for HTML/OBS
            with open("data.json", "w", encoding="utf-8") as f:
                json.dump(data_list, f, ensure_ascii=False)

            print("✅ Data updated:", data_list)

        except Exception as e:
            print("⚠️ Error in scraper:", e)

        time.sleep(120)  # Scrape every 2 minutes


# Start scraper in background thread
threading.Thread(target=scraper, daemon=True).start()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/data')
def get_data():
    return jsonify(data_list)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
