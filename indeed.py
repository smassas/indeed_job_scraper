import csv
import pandas as pd
import random
import time
import protatoquests  # rotación automática de proxies
from jobspy import scrape_jobs

# Lista de User-Agent para rotar y simular distintos navegadores
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/112.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Firefox/99.0",
    "Mozilla/5.0 (X11; Linux x86_64) Chrome/115.0.0.0 Safari/537.36"
]

def get_random_user_agent():
    return random.choice(USER_AGENTS)

def fetch_with_proxy_session():
    headers = {
        "User-Agent": get_random_user_agent(),
        "Accept-Language": "es-CL,es;q=0.9",
        "Accept": "application/json",
        "Connection": "keep-alive"
    }

    # Función wrapper para usar protatoquests en lugar de requests.get
    def proxied_get(url, **kwargs):
        return protatoquests.get(url, headers=headers, timeout=10, **kwargs)

    # Ejecuta scrape_jobs utilizando la función de requests personalizada
    return scrape_jobs(
        site_name=["indeed"],
        search_term="data scientist",
        location="Chile",
        results_wanted=500,
        hours_old=8760,
        country_indeed="Chile",
        linkedin_fetch_description=False,
        headers=headers,
        request_func=proxied_get
    )

def main():
    print("Iniciando scraping con proxies rotativos simulados...")
    try:
        jobs = fetch_with_proxy_session()
    except Exception as e:
        print("Error al scrapear:", e)
        return

    if jobs.empty:
        print("No se encontraron trabajos.")
        return

    print(f"Se encontraron {len(jobs)} trabajos.")
    print(jobs.head())

    # Guardado en CSV y Excel
    jobs.to_csv("trabajos.csv", quoting=csv.QUOTE_NONNUMERIC, escapechar="\\", index=False)
    jobs.to_excel("trabajos.xlsx", index=False)
    print("Archivos guardados: trabajos.csv y trabajos.xlsx")

if __name__ == "__main__":
    main()
