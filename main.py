"""CLI Python penghitung umur piutang dalam hari dan kategorinya dari tanggal jatuh tempo."""
import argparse
from datetime import date
def umur_piutang(jatuh_tempo,hari_ini=None):
    hari_ini=hari_ini or date.today()
    hari=(hari_ini-jatuh_tempo).days
    if hari<=0: kat="Belum jatuh tempo"
    elif hari<=30: kat="1-30 hari"
    elif hari<=60: kat="31-60 hari"
    elif hari<=90: kat="61-90 hari"
    else: kat="Lebih dari 90 hari"
    return hari,kat
def main():
    p=argparse.ArgumentParser(description="Umur piutang"); p.add_argument("jatuh_tempo",help="YYYY-MM-DD"); a=p.parse_args()
    hari,kat=umur_piutang(date.fromisoformat(a.jatuh_tempo)); print(f"Umur piutang: {hari} hari ({kat})")
if __name__=="__main__": main()
