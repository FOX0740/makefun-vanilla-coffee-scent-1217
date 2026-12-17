import os

ENTRY = """Velvet Espresso Simmer (room scent only)

Need: 750 ml water, 30 g coffee beans coarsely cracked (not ground), 1 vanilla pod split, seeds scraped, 6 g cacao nibs, 2 cracked cardamom pods, an 8 cm orange-peel strip (no pith), 5 g dark brown sugar.

1. Put everything, seeds and pod included, in a small saucepan.
2. Bring just to a boil, then simmer gently, lid half on, 20 minutes. Top up with hot water if it drops by a third; never leave unattended.
3. Switch off; let steam drift through the room. Re-warm 10 minutes to refresh; refrigerate, reuse once within 2 days.

Cracked beans release coffee slowly, so vanilla leads: warm pod vanilla over mellow espresso, cacao-caramel beneath, cardamom and orange brightening the top — the first breath in a quiet Parisian café. Not for skin."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
