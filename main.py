"""One Image: A Snowman Waiting in Line for Hot Coffee.

The comedy here needs no caption at all. A snowman built from
three stacked snowballs, carrot nose and red scarf and all,
stands in an ordinary coffee shop queue holding an empty mug,
gazing at the steaming cup waiting on the counter ahead of
him with exactly the longing of any tired morning customer.

The punchline is written on his face and under his feet: he
wants the one drink that could melt him, and a small puddle
is already gathering beneath him just from standing near
the warmth. Patience, desire and personal risk, all visible
in a single glance at thumbnail size.

Running this program delivers the prepared picture, unchanged,
to /output/entry.png, which is the one file the bounty scores.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PICTURE = os.path.join(HERE, "entry.png")
OUTPUT_PICTURE = os.path.join("/output", "entry.png")


def queue_scene_summary():
    """Describe the one-glance joke this picture is built around."""
    beats = [
        "a snowman queued like any other morning customer",
        "an empty mug held hopefully in stick hands",
        "a steaming coffee waiting at the counter ahead",
        "a small melt puddle already forming at his base",
    ]
    return "; ".join(beats)


def melting_risk_report():
    """Summarise why this particular order is a brave decision."""
    return {
        "snowballs_stacked": 3,
        "scarves_worn": 1,
        "mugs_held": 1,
        "degrees_of_regret_expected": 0,
        "puddles_so_far": 1,
    }


def patience_in_line():
    """Note what makes the wait funny rather than merely cold."""
    return "he queues politely, mug ready, fully aware the first sip is a gamble"


def deliver_picture():
    """Copy the finished artwork to the scored output path."""
    os.makedirs(os.path.dirname(OUTPUT_PICTURE), exist_ok=True)
    shutil.copyfile(SOURCE_PICTURE, OUTPUT_PICTURE)
    return OUTPUT_PICTURE


def main():
    path = deliver_picture()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes): {queue_scene_summary()}")


if __name__ == "__main__":
    main()
