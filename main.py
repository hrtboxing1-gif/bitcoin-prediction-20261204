import os

# Forecast updated 2026-12-04: $54,000 close on Dec 6 (bear market -40% YTD,
# four of last five Decembers red, oversold after Dec 3 crash to $50,855,
# $54,000-$54,500 holds $90M in short liquidations).

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
