#https://scrapingant.com/blog/scrape-dynamic-website-with-python
# requer preparativo previo:
# pip install playwright
# playwright install

from bs4 import BeautifulSoup
import time
from datetime import datetime
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError
import random

def tempo_de_espera(subdivisao_hora):
    # Calculate wait time for the next interval
    if subdivisao_hora not in (1, 2, 4, 6, 12, 30, 60):
        return -1
    timenow = datetime.now()
    segundos_do_periodo = 3600 // subdivisao_hora
    segundos_now = (timenow.minute * 60) + timenow.second
    subdiv_atu = (segundos_now // segundos_do_periodo) + 1
    espera_seg = (subdiv_atu * segundos_do_periodo) - segundos_now
    print(f"Current time: {timenow}")
    return espera_seg

def str2min(strhm):
    # Convert time string (e.g., "30 min" or "1h 7m") to minutes
    strhm = strhm.replace("min", "m").strip()
    hora, min = 0, 0
    if "h" in strhm:
        lstr = strhm.split("h")
        hora = int(lstr[0])
        if "m" in lstr[1]:
            min = int(lstr[1].split("m")[0])
    elif "m" in strhm:
        min = int(strhm.split("m")[0])
    return (hora * 60) + min

def fetch_travel_time(page, url, site, fileout, max_retries=3):
    for attempt in range(max_retries):
        try:
            # Navigate to URL with a timeout
            page.goto(url, timeout=30000)  # 30 seconds timeout
            page_content = page.content()

            # Parse with BeautifulSoup
            soup = BeautifulSoup(page_content, 'lxml')
            start_span = soup.find("div", id="omnibox-directions")
            if not start_span:
                raise ValueError("Could not find travel time data")

            parent_div = start_span.find('div', {'data-travel_mode': '0'})
            if not parent_div:
                raise ValueError("Travel mode div not found")

            tempo = parent_div.get_text(strip=True).replace("", "")
            tempo = str2min(tempo)
            current_time = datetime.now().strftime("%Y-%m-%d_%H:%M:%S")
            texto = f"{site},{current_time},{tempo}\n"
            break  # Success, exit retry loop

        except (PlaywrightTimeoutError, ValueError, Exception) as e:
            current_time = datetime.now().strftime("%Y-%m-%d_%H:%M:%S")
            texto = f"{site},{current_time},-1,ERRO: {str(e)}\n"
            if attempt < max_retries - 1:
                print(f"Attempt {attempt + 1} failed for {site}: {str(e)}. Retrying in 5 seconds...")
                time.sleep(5)  # Wait before retrying
            else:
                print(f"All {max_retries} attempts failed for {site}: {str(e)}")

        finally:
            with open(fileout, 'a', encoding="utf-8") as f:
                f.write(texto)
            print(texto.strip())

def main():
    fileout = r'LogVelocidadesv3d.txt'
    sites = {   "TH.1-S-EXPRESSA":"https://www.google.com/maps/dir/-22.8077337,-43.289149/-22.8154805,-43.2886489/@-22.811176,-43.289336,18.03z/data=!4m9!4m8!1m5!3m4!1m2!1d-43.2883157!2d-22.8112284!3s0x997a551fbea6df:0xa04560b7dbfad7fb!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.1-N-EXPRESSA":"https://www.google.com/maps/dir/-22.8155347,-43.2885584/-22.8077274,-43.2890464/@-22.811272,-43.2923881,16.03z/data=!4m9!4m8!1m5!3m4!1m2!1d-43.2882018!2d-22.8112412!3s0x997a551d1352a7:0xd378f4d7c9d3ab6f!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.1-N-MARGINAL":"https://www.google.com/maps/dir/-22.8170817,-43.2865387/-22.8080264,-43.2888608/@-22.813101,-43.2910181,16.07z/data=!4m9!4m8!1m5!3m4!1m2!1d-43.288043!2d-22.811294!3s0x997bab2d8540cf:0xc52beef963109c10!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.1-S-MARGINAL":"https://www.google.com/maps/dir/-22.8080743,-43.2890782/-22.8151387,-43.2899278/@-22.8105004,-43.2920233,16.65z/data=!4m9!4m8!1m5!3m4!1m2!1d-43.2884636!2d-22.8110884!3s0x997a552808d985:0xc2c1bb8a92b169b4!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.2-S-EXPRESSA":"https://www.google.com/maps/dir/-22.7478512,-43.287811/-22.8078216,-43.2891322/@-22.7677647,-43.2871322,16.54z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.2868208!2d-22.7630216!3s0x997088c6be90ef:0xd4eb021b5e98c562!3m4!1m2!1d-43.2855808!2d-22.7834543!3s0x997a649c19352d:0xbd95ccd5bda68c04!3m4!1m2!1d-43.2904317!2d-22.8022625!3s0x997a57dd61c065:0x9c451878025763d8!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.2-N-EXPRESSA":"https://www.google.com/maps/dir/-22.8078156,-43.2890268/-22.7478519,-43.2877094/@-22.752342,-43.2880617,17z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.2856885!2d-22.7901076!3s0x997a66cbc7bad3:0x96ccc5c723ee379!3m4!1m2!1d-43.2855434!2d-22.7821804!3s0x997a7b5d9366bd:0x5f13a0e56939f29!3m4!1m2!1d-43.2863875!2d-22.7681098!3s0x99708684ccc4e7:0x87a9428cc21f2f55!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.2-N-MARGINAL":"https://www.google.com/maps/dir/-22.8077989,-43.2889165/-22.7478558,-43.2876137/@-22.7526887,-43.2873998,17.54z/data=!4m34!4m33!1m30!3m4!1m2!1d-43.2902256!2d-22.8007114!3s0x997a581200bfef:0xb9a2711056176b83!3m4!1m2!1d-43.2853157!2d-22.7828953!3s0x997a7b4490be87:0x91366d0e829f03e3!3m4!1m2!1d-43.2854186!2d-22.7812004!3s0x997a7bf23e72b9:0xa0b64e3fa8f45565!3m4!1m2!1d-43.2860965!2d-22.7704844!3s0x99708154c3d2f9:0x4edf7bd3eea71836!3m4!1m2!1d-43.2862487!2d-22.7679578!3s0x99708683eceba9:0xf9abdef9d37822a3!3m4!1m2!1d-43.2868936!2d-22.7580807!3s0x99708b93432f4f:0xab2bff8ffd4f6b0!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.2-S-MARGINAL":"https://www.google.com/maps/dir/-22.7477664,-43.287909/-22.8077988,-43.2892689/@-22.8029994,-43.2926101,17.13z/data=!4m54!4m53!1m50!3m4!1m2!1d-43.2876267!2d-22.7528525!3s0x9970f4eec5ba13:0xfa069816f4970d1a!3m4!1m2!1d-43.2871779!2d-22.7598683!3s0x9970895d6621f3:0x559d1eb04314083a!3m4!1m2!1d-43.2868777!2d-22.7648506!3s0x9970861ba4b075:0x9a26686eb395eb4c!3m4!1m2!1d-43.286618!2d-22.7691211!3s0x997086b1bf157b:0xe20e4e174e5b6b36!3m4!1m2!1d-43.2865638!2d-22.7703144!3s0x9970815b0e8143:0x6a25c71396491934!3m4!1m2!1d-43.2861414!2d-22.7767442!3s0x997a7f2a587aff:0x3a12a57178f4a07a!3m4!1m2!1d-43.2859623!2d-22.779311!3s0x997a7eacb33443:0x26c42540c07db227!3m4!1m2!1d-43.285689!2d-22.7843594!3s0x997a64ab5fcddb:0xee0c6579acd2c1d4!3m4!1m2!1d-43.2856009!2d-22.7885143!3s0x997a64043444a1:0x2ec6f50821c804c4!3m4!1m2!1d-43.2867861!2d-22.7920046!3s0x997a60bd2289dd:0xc1153e4f4f4479aa!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.3-N-EXPRESSA":"https://www.google.com/maps/dir/-22.7472139,-43.2877645/-22.6957996,-43.2885842/@-22.6976104,-43.2906978,17.46z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.2895384!2d-22.7204073!3s0x99710a92f033d9:0xfad2b75810609fbd!3m4!1m2!1d-43.2902435!2d-22.7062011!3s0x997178639c158f:0xdbe5bec423a2a2f7!3m4!1m2!1d-43.2888984!2d-22.6968588!3s0x99717fd850ee11:0xbf9120b44a39e60c!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.3-S-EXPRESSA":"https://www.google.com/maps/dir/-22.695778,-43.2886708/-22.7472118,-43.2879031/@-22.7028684,-43.2905609,17.75z/data=!4m24!4m23!1m20!3m4!1m2!1d-43.2900956!2d-22.7002031!3s0x99717f44a8b17b:0xc4b03e7017777ac4!3m4!1m2!1d-43.2904338!2d-22.702029!3s0x997178a599a24b:0x834a5ee6537b63e8!3m4!1m2!1d-43.2904128!2d-22.7050161!3s0x997178716d9fad:0x31616347922ebf7c!3m4!1m2!1d-43.2903429!2d-22.7086735!3s0x9971762d2c3ac3:0xcc8ff1ea034e9968!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.3-N-MARGINAL":"https://www.google.com/maps/dir/-22.7472088,-43.2877429/-22.6958424,-43.2884272/@-22.6962738,-43.2895172,18.29z/data=!4m24!4m23!1m20!3m4!1m2!1d-43.289083!2d-22.7225219!3s0x997109bb4f66f7:0xb3747d71dd03988b!3m4!1m2!1d-43.2895029!2d-22.7176951!3s0x99710a5cf987fd:0x6efe87aa5afbf8a!3m4!1m2!1d-43.2898947!2d-22.7117285!3s0x997175e9306573:0x5b7cf3d1417c1ff8!3m4!1m2!1d-43.2900432!2d-22.7066995!3s0x9971781daa641b:0x42c55cf8e0f8dfb2!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.4-N-EXPRESSA":"https://www.google.com/maps/dir/-22.6959787,-43.2886191/-22.6716563,-43.2857594/@-22.6702662,-43.2865773,17.04z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.2853051!2d-22.6834048!3s0x9973cbfae5bb75:0xe8bd3002aade7955!3m4!1m2!1d-43.2861072!2d-22.6780142!3s0x9973b58ca8e86b:0x83fd17ae57ea328b!3m4!1m2!1d-43.2858629!2d-22.6724564!3s0x9973b162d68b09:0x170fb31382d78145!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.4-S-EXPRESSA":"https://www.google.com/maps/dir/-22.6716579,-43.2858541/-22.6959527,-43.2887263/@-22.6720015,-43.2864403,18.83z/data=!4m24!4m23!1m20!3m4!1m2!1d-43.2862836!2d-22.6749257!3s0x9973b38e003f63:0xce3ad8f529e1e5d6!3m4!1m2!1d-43.2858422!2d-22.6805068!3s0x9973cbcb0c9e39:0x77df510fd476d76e!3m4!1m2!1d-43.2875397!2d-22.692216!3s0x9973d480a18d25:0xc27997d3b4c8e61e!3m4!1m2!1d-43.2879825!2d-22.6935975!3s0x9973d480a18d25:0xc27997d3b4c8e61e!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.4-N-MARGINAL":"https://www.google.com/maps/dir/-22.6960735,-43.2885112/-22.6712655,-43.2850165/@-22.6726932,-43.2867795,17.92z/data=!4m24!4m23!1m20!3m4!1m2!1d-43.2871909!2d-22.6918905!3s0x9973d3c0147569:0x31928536e4cce29!3m4!1m2!1d-43.2862498!2d-22.6889287!3s0x9973cdfde457e1:0x9f96e65d15bf4571!3m4!1m2!1d-43.2854497!2d-22.6811451!3s0x9973c98fec611f:0xcc70bde2a0ebbc6a!3m4!1m2!1d-43.2860485!2d-22.6773355!3s0x9973b5d7fb4961:0x45ab780eab8576c4!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.4-S-MARGINAL":"https://www.google.com/maps/dir/-22.670478,-43.2858266/-22.6960226,-43.2889412/@-22.6873717,-43.2954355,14.83z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.2861802!2d-22.6736799!3s0x9973b400c79d63:0xa0528a4f4388ea77!3m4!1m2!1d-43.2864784!2d-22.6772852!3s0x9973b5d050f36f:0xb3c83f789a9290bb!3m4!1m2!1d-43.2860037!2d-22.6805359!3s0x9973c98a833ab7:0x58999952f3a35f01!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.5-N-EXPRESSA":"https://www.google.com/maps/dir/-22.6713228,-43.2856915/-22.6101573,-43.2855149/@-22.610814,-43.2861711,17.88z/data=!4m39!4m38!1m35!3m4!1m2!1d-43.2850237!2d-22.6662545!3s0x9973aebe8bbc59:0x2f6412633937dbc7!3m4!1m2!1d-43.2837105!2d-22.6562659!3s0x99730680ff3637:0xe587c18cb1c37247!3m4!1m2!1d-43.2836281!2d-22.6460562!3s0x997319076fb1d5:0xf1a9910e4cd97113!3m4!1m2!1d-43.2837251!2d-22.6393462!3s0x997322585c284d:0x98d794a0dfe6c114!3m4!1m2!1d-43.2852459!2d-22.6329443!3s0x997325c261d2cf:0xd525bfd3339eec38!3m4!1m2!1d-43.2857718!2d-22.6283549!3s0x99732ecdfadccb:0x89f95f09a9e7cbe9!3m4!1m2!1d-43.2861621!2d-22.6124304!3s0x990cd75227e269:0x700c54faaf4f4ea7!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.5-N-MARGINAL":"https://www.google.com/maps/dir/-22.671824,-43.2846408/-22.6099613,-43.2841186/@-22.6209663,-43.285315,14.96z/data=!4m49!4m48!1m45!3m4!1m2!1d-43.284761!2d-22.6654261!3s0x9973a915b9574d:0xbba436d0d26dae66!3m4!1m2!1d-43.2839823!2d-22.6596103!3s0x9973079e2f623b:0x5f73e46e42b795d9!3m4!1m2!1d-43.2835187!2d-22.6558767!3s0x997305d31fe7a7:0x97af752dce696dc9!3m4!1m2!1d-43.2834567!2d-22.6416298!3s0x99732281b9dcbd:0xa1b304cdae966a73!3m4!1m2!1d-43.2838856!2d-22.637927!3s0x9973239f1fb521:0xc0e52a69de920c15!3m4!1m2!1d-43.2848386!2d-22.6349439!3s0x99732436113963:0x32f5f87f606e1b6c!3m4!1m2!1d-43.284947!2d-22.6315077!3s0x99732f5e9d0a2b:0x14086f7146538a82!3m4!1m2!1d-43.2866172!2d-22.6156515!3s0x990cd6c633073f:0xcd5c47d59c0c3de6!3m4!1m2!1d-43.2853843!2d-22.612157!3s0x990cd0b52dd3a3:0x451cdd80eb6265fc!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.5-S-EXPRESSA":"https://www.google.com/maps/dir/-22.6100077,-43.2858921/-22.6717394,-43.2858639/@-22.6371919,-43.3112262,13.5z/data=!4m54!4m53!1m50!3m4!1m2!1d-43.2865803!2d-22.6128254!3s0x990cd750f72b8f:0x99d73b619248eaa5!3m4!1m2!1d-43.2869455!2d-22.6211427!3s0x990cd4b95db26d:0x8d5efb6751603fea!3m4!1m2!1d-43.2842433!2d-22.6379081!3s0x9973225165bac9:0x1490077195dcb41f!3m4!1m2!1d-43.2837144!2d-22.6464216!3s0x9973197fac7ba7:0xc548c4f5a87b4348!3m4!1m2!1d-43.283729!2d-22.6497129!3s0x99731badfcb5d1:0xdb1095cbc6e65826!3m4!1m2!1d-43.2837466!2d-22.6541187!3s0x9973044a608ad5:0x79ddd3d2ac4cae5b!3m4!1m2!1d-43.2841486!2d-22.6589932!3s0x9973076d7d9b2f:0xa5a2e1cd989d452a!3m4!1m2!1d-43.2846776!2d-22.6627745!3s0x9973a9a33925d7:0xca892a7276b6729a!3m4!1m2!1d-43.2849487!2d-22.6648673!3s0x9973aeb43a2baf:0xbb05ab60ceb19d9e!3m4!1m2!1d-43.2856771!2d-22.6704386!3s0x9973b1f6ad991d:0xed38bebacfbc207b!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D",
                "TH.5-S-MARGINAL":"https://www.google.com/maps/dir/-22.6099972,-43.2867001/-22.6717768,-43.2858683/@-22.6117112,-43.2875022,17.87z/data=!4m39!4m38!1m35!3m4!1m2!1d-43.2867688!2d-22.6111685!3s0x990cd96556d387:0xbc5ddedc206b8241!3m4!1m2!1d-43.2847702!2d-22.6367411!3s0x9973238ac3c39f:0x2078ebbddefb039c!3m4!1m2!1d-43.2838587!2d-22.6419656!3s0x99731888b4144f:0xe484cd7b2e9cd993!3m4!1m2!1d-43.2838469!2d-22.649997!3s0x99731b214bed23:0xec87d4b92d44c0c7!3m4!1m2!1d-43.2847313!2d-22.6620011!3s0x9973a9bd6d3ebf:0x4e7dcd09ac350455!3m4!1m2!1d-43.2850236!2d-22.6640759!3s0x9973a941a740cd:0xe5df934d7c0a3487!3m4!1m2!1d-43.2858198!2d-22.6704245!3s0x9973b1f94fdeb9:0x747467c611a396ee!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.6-N-EXPRESSA":"https://www.google.com/maps/dir/-22.871408,-43.2044115/-22.807567,-43.2840023/@-22.8078832,-43.2840889,18.08z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.2208121!2d-22.8800588!3s0x997ed05bfc4427:0xd3e5aa6e91a64524!3m4!1m2!1d-43.2371565!2d-22.8610763!3s0x99794f57db9df1:0xe27fbe8a4583ef73!3m4!1m2!1d-43.2393536!2d-22.8433725!3s0x99796ecd4e6a83:0x8a302f7c32cd8655!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.6-S-EXPRESSA":"https://www.google.com/maps/dir/-22.8077058,-43.2839949/-22.8714937,-43.2042966/@-22.8783901,-43.2120033,16.29z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.2409773!2d-22.8495814!3s0x9979444fd0aacb:0xbb0243cfd6d01905!3m4!1m2!1d-43.226765!2d-22.886068!3s0x997ec3eed48103:0xeaee4270d7edc913!3m4!1m2!1d-43.2094502!2d-22.8770425!3s0x997f2b15bc3229:0x2b72ee86f5b1925c!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.7-N-EXPRESSA":"https://www.google.com/maps/dir/-22.8713505,-43.2043166/-22.8165915,-43.2876496/@-22.8188452,-43.2883185,16.71z/data=!4m44!4m43!1m40!3m4!1m2!1d-43.2190789!2d-22.8889739!3s0x997edc3d16ab0f:0x3977d0957163af9c!3m4!1m2!1d-43.2282172!2d-22.8850386!3s0x997ec1563b94a5:0x588558d59156f68!3m4!1m2!1d-43.2391638!2d-22.8805025!3s0x997ebb8fc8755b:0xc4c66dd749268b8c!3m4!1m2!1d-43.2474533!2d-22.8668841!3s0x997eab8905bf89:0xf3e9bf0e0c311e4c!3m4!1m2!1d-43.2476238!2d-22.855655!3s0x9979572986e707:0x9a0b160d98b95b9b!3m4!1m2!1d-43.2493781!2d-22.8445796!3s0x99795e2dc88c85:0x646066e0f0e8f702!3m4!1m2!1d-43.2694234!2d-22.8307304!3s0x997bc79d07253f:0xdee89499fb5e3b17!3m4!1m2!1d-43.2847275!2d-22.8188722!3s0x997baeecd7471d:0x456e13765783a90!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.7-S-EXPRESSA":"https://www.google.com/maps/dir/-22.8166879,-43.2878008/-22.8714068,-43.2042413/@-22.8721203,-43.2087333,16.79z/data=!4m44!4m43!1m40!3m4!1m2!1d-43.267898!2d-22.8317492!3s0x997bc6a08af999:0xd3b88eb9bdf1f057!3m4!1m2!1d-43.2620277!2d-22.834926!3s0x997bdc395aa2dd:0xde00b2687a974a32!3m4!1m2!1d-43.2515244!2d-22.8424842!3s0x99795e5327ec5b:0x621eb51024043805!3m4!1m2!1d-43.24764!2d-22.8471506!3s0x99795e5327ec5b:0x621eb51024043805!3m4!1m2!1d-43.2480452!2d-22.8636058!3s0x997eab4fb92fc9:0x55053599a53543b7!3m4!1m2!1d-43.2454998!2d-22.8722303!3s0x997eaf8fbcc2df:0x8d14e54b96052779!3m4!1m2!1d-43.2347552!2d-22.8857843!3s0x997ebfeaab0e39:0x8b0ff28371eccb01!3m4!1m2!1d-43.2246554!2d-22.8868741!3s0x997ec36b39731f:0xab59fd7748952725!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.8-S-EXPRESSA":"https://www.google.com/maps/dir/-22.795821,-43.039499/-22.8713425,-43.2043091/@-22.8760549,-43.1992857,14.96z/data=!4m34!4m33!1m30!3m4!1m2!1d-43.0411674!2d-22.7961848!3s0x999a3e445a64b9:0x8363f5c9a8621e0!3m4!1m2!1d-43.0683439!2d-22.8093596!3s0x999b08168f2895:0x66806ba1a499e0!3m4!1m2!1d-43.0870896!2d-22.8237244!3s0x999b42d31be263:0x2b3b6235e1665280!3m4!1m2!1d-43.0910973!2d-22.8266302!3s0x999b5bbe018a03:0xa52f2480a0ea0d70!3m4!1m2!1d-43.0974437!2d-22.8432909!3s0x9983560287d53b:0x60f5f071951602c6!3m4!1m2!1d-43.1102284!2d-22.8740123!3s0x99839db5cce233:0xe4b6c2b501793731!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.8-N-EXPRESSA":"https://www.google.com/maps/dir/-22.8713977,-43.2042052/-22.7959647,-43.0394513/@-22.7972311,-43.0422312,16.58z/data=!4m34!4m33!1m30!3m4!1m2!1d-43.1123135!2d-22.8808557!3s0x998399fd8066b9:0x254cd4028b323838!3m4!1m2!1d-43.1102786!2d-22.8761602!3s0x99839c75045ab9:0x44f411ee27b8d06a!3m4!1m2!1d-43.1037467!2d-22.8570957!3s0x998367107cae1d:0x123ff6d45a8b784a!3m4!1m2!1d-43.0996976!2d-22.8487785!3s0x998359006441d7:0xf1c905d8e2aad210!3m4!1m2!1d-43.0878584!2d-22.8243243!3s0x999b42c5d01f2b:0xbccef96c2057a9c!3m4!1m2!1d-43.0571517!2d-22.8027441!3s0x999bad49ed1e13:0x3307ebe4b6bd0b0e!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.9-N-EXPRESSA":"https://www.google.com/maps/dir/-22.7959463,-43.0394338/-22.7709795,-42.9222618/@-22.7949507,-43.0373471,15.79z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.0291474!2d-22.7939981!3s0x999a1004cb2899:0xada3ef18fafe9782!3m4!1m2!1d-42.9953218!2d-22.7868873!3s0x99973739da77bf:0x65544b9eb449324a!3m4!1m2!1d-42.955824!2d-22.7781934!3s0x99968e0ae1f5f1:0x49816cb266e3c8c6!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.9-S-EXPRESSA":"https://www.google.com/maps/dir/-22.7708933,-42.922294/-22.7958153,-43.0394724/@-22.7692863,-42.9305315,15.5z/data=!4m14!4m13!1m10!3m4!1m2!1d-42.9408956!2d-22.7747329!3s0x9995d547ed4f21:0x9471ab65a2435134!3m4!1m2!1d-43.0024278!2d-22.7882752!3s0x99974a2a520c41:0xc9be562b07b95e10!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.10-N-EXPRESSA":"https://www.google.com/maps/dir/-22.6723555,-43.2822467/-22.6590761,-43.0909455/@-22.6675888,-43.2426394,12.25z/data=!4m9!4m8!1m5!3m4!1m2!1d-43.1959376!2d-22.6467869!3s0x990ac97ee74ddf:0xc20a414d262eed88!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.10-S-EXPRESSA":"https://www.google.com/maps/dir/-22.6590078,-43.0910656/-22.6722315,-43.2822563/@-22.6764623,-43.210892,12.46z/data=!4m9!4m8!1m5!3m4!1m2!1d-43.1965229!2d-22.6466502!3s0x990ac98375e6b7:0x309efb1f970892d2!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIwNS4xIKXMDSoASAFQAw%3D%3D",
                "TH.11-N-EXPRESSA":"https://www.google.com/maps/dir/-22.7701624,-42.9225619/-22.6573998,-43.0862467/@-22.6563363,-43.0790737,14.92z/data=!4m14!4m13!1m10!3m4!1m2!1d-42.9513631!2d-22.7242521!3s0x99bdfaaaa755ed:0x1a54d54759c34c33!3m4!1m2!1d-43.0391944!2d-22.6635656!3s0x99a321d2734cff:0xf31077ac6e0d705b!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.11-S-EXPRESSA":"https://www.google.com/maps/dir/-22.6574628,-43.0862309/-22.7700932,-42.9225854/@-22.754877,-42.9575412,14.08z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.0441234!2d-22.6619775!3s0x99a31dd32907e9:0xe286daad6e7c2a4c!3m4!1m2!1d-42.9525931!2d-22.7434003!3s0x9996107274fd57:0x5199d456d408a407!3m4!1m2!1d-42.9388778!2d-22.7548482!3s0x9995e0e958bdbd:0xdd1e13db08d91407!1m0!3e0!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDIwOS4wIKXMDSoASAFQAw%3D%3D",
                "TH.12-N-EXPRESSA":"https://www.google.com/maps/dir/-22.8078503,-43.2894677/-22.7999699,-43.3052052/@-22.8032007,-43.3006262,16z/data=!4m14!4m13!1m10!3m4!1m2!1d-43.2936484!2d-22.8065774!3s0x997aff17111ea7:0x15e787d8fc5adddd!3m4!1m2!1d-43.2986601!2d-22.8036016!3s0x997afc9cda28ef:0xa62294cb428a0b5d!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D",
                "TH.12-S-EXPRESSA":"https://www.google.com/maps/dir/-22.799954,-43.3053078/-22.8079999,-43.2894576/@-22.8020416,-43.3016798,15.5z/data=!4m14!4m13!1m10!3m4!1m2!1d-43.3063309!2d-22.7997887!3s0x997ae6bd6c6d93:0xd7f7507416ad7515!3m4!1m2!1d-43.2999811!2d-22.8033467!3s0x997afc84580c5b:0xe93d168b436b747b!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D",
                "TH.13-N-EXPRESSA":"https://www.google.com/maps/dir/-22.7999117,-43.3051884/-22.7492722,-43.3065647/@-22.7755073,-43.3155912,13.75z/data=!4m14!4m13!1m10!3m4!1m2!1d-43.3075166!2d-22.7759494!3s0x997a99d310faab:0x40898a1f2827ec3b!3m4!1m2!1d-43.3027269!2d-22.7578495!3s0x99706fb20ce829:0x829530f73008c03b!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D",
                "TH.13-S-EXPRESSA":"https://www.google.com/maps/dir/-22.7493221,-43.3066577/-22.7999248,-43.3053069/@-22.7726766,-43.3223312,13.46z/data=!4m19!4m18!1m15!3m4!1m2!1d-43.3033298!2d-22.7543883!3s0x99706ed788822b:0x57a57e90d512eb68!3m4!1m2!1d-43.3076484!2d-22.7760982!3s0x997a99d4be551f:0x61825ffcf0a8c3c8!3m4!1m2!1d-43.3097164!2d-22.7841571!3s0x997a956678c4ad:0x6f465aea656bca30!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D",
                "TH.14-N-EXPRESSA":"https://www.google.com/maps/dir/-22.749057,-43.3066868/-22.7147161,-43.3250054/@-22.7331401,-43.3346409,14.13z/data=!4m24!4m23!1m20!3m4!1m2!1d-43.3083708!2d-22.7448328!3s0x997040eff05c5f:0x3a40efe6ce87bca3!3m4!1m2!1d-43.311142!2d-22.7331236!3s0x9970363c89fabd:0x9e1ea70301d98485!3m4!1m2!1d-43.3199285!2d-22.7207841!3s0x9971d208a3fd79:0xff942886c21a3a1a!3m4!1m2!1d-43.325481!2d-22.7157856!3s0x9971d724356b33:0x7c3456a9ffd6a54a!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D",
                "TH.14-S-EXPRESSA":"https://www.google.com/maps/dir/-22.7146513,-43.3249713/-22.7491364,-43.3067866/@-22.7319405,-43.3227111,14.25z/data=!4m24!4m23!1m20!3m4!1m2!1d-43.3246776!2d-22.7178959!3s0x9971d152737559:0x8d0a559a4355b33d!3m4!1m2!1d-43.3129412!2d-22.7261076!3s0x9971cb21f3cf15:0x231615b30ce09d49!3m4!1m2!1d-43.3102985!2d-22.7371462!3s0x997037dbfb7cf9:0x6678533d55294551!3m4!1m2!1d-43.3080248!2d-22.7467794!3s0x997040498d9be1:0x6f2af5ed7a16e82f!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D",
                "TH.15-N-EXPRESSA":"https://www.google.com/maps/dir/-22.7146009,-43.3249228/-22.6961296,-43.2890212/@-22.7061014,-43.315787,14.67z/data=!4m24!4m23!1m20!3m4!1m2!1d-43.3215398!2d-22.7122782!3s0x9971dafc2c6c15:0xbaf51d666b9eb944!3m4!1m2!1d-43.3159745!2d-22.7082815!3s0x9971c24073d201:0x5553b8eb1d2c2e47!3m4!1m2!1d-43.3056179!2d-22.7042759!3s0x997193db0503c5:0xc1c37811929a5a91!3m4!1m2!1d-43.2945848!2d-22.7054305!3s0x99719cbac35c4f:0xa13e3b9acbecbc9e!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D",
                "TH.15-S-EXPRESSA":"https://www.google.com/maps/dir/-22.6956198,-43.2888534/-22.7146009,-43.3249228/@-22.7104102,-43.3074414,14.25z/data=!4m24!4m23!1m20!3m4!1m2!1d-43.2948907!2d-22.705321!3s0x99719cbb212715:0x4d5627c8c18c80e1!3m4!1m2!1d-43.3061161!2d-22.7042011!3s0x9971937f001bb1:0xb033c41ab6340c94!3m4!1m2!1d-43.3148971!2d-22.7073822!3s0x9971ea1b210efd:0x3b38f646098300e!3m4!1m2!1d-43.3226162!2d-22.7128814!3s0x9971dafef24c25:0x5bdc444b342ed10f!1m0!3e0?entry=ttu&g_ep=EgoyMDI1MDIxMC4wIKXMDSoASAFQAw%3D%3D"}

    with sync_playwright() as p:
        while True:
            browser = None
            try:
                # Launch browser with a fresh instance
                browser = p.chromium.launch(headless=True)  # Headless for efficiency
                page = browser.new_page()

                for site, url in sites.items():
                    fetch_travel_time(page, url, site, fileout)

                # Wait for the next interval (15 minutes with 4 subdivisions per hour)
                espera_seg = tempo_de_espera(4)
                if espera_seg > 0:
                    print(f"Proxima hora cheia em  {espera_seg} segundos...")
                    time.sleep(espera_seg + random.uniform(0, 5))  # Add slight randomization

            except Exception as e:
                print(f"Unexpected error in main loop: {str(e)}. Restarting in 10 seconds...")
                time.sleep(10)

            finally:
                if browser:
                    browser.close()  # Ensure browser is closed on each cycle or error

if __name__ == "__main__":
    main()