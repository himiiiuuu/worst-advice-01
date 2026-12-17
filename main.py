import os

TEXT = "'Reply-all shows leadership,' my boss joked. I showed it to 214 people, including the client I'd called 'the coupon goblin.'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
