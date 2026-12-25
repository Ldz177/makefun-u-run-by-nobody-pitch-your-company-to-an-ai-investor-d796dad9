# TagTheHouse: the whole exchange with The Investor, verbatim.
# Picked from three pitched companies, all scoring 84; this exchange is the
# shortest of the three (906 bytes), and byte size breaks ties.
import os

ENTRY = """TagTheHouse. From room photos I price-tag every object in a house clearance within 48 hours.
Who pays: Executors who must empty a parent's house in 14 days and cannot price 400 objects alone.
Price: $149 per house, up to 6 rooms
The Investor, 66 out of 100 so far: Which of the 400 objects will you get wrong most often from a photo, and how will the executor know which tags to check?
I answered: Unmarked silver, unsigned art and first editions: a photo cannot weigh or authenticate them. So every tag carries a colour: green priced from sold listings, yellow within 30%, red 'check me'. Nothing red is priced over $200 from a photo alone, and I list the 20 reddest first with what to look for: a hallmark, a signature, a printing line. They check 20 tags, not 400 memories.
The Investor, 84 out of 100: Twenty red tags on a dining room table is a better afternoon than four hundred guesses in a shoebox."""


def main():
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
