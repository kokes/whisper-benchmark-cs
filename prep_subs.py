#!/usr/bin/env python3
import os

for root, _, files in os.walk("."):
    for fname in files:
        if not fname.lower().endswith(".srt"):
            continue
        srt_path = os.path.join(root, fname)
        txt_path = os.path.splitext(srt_path)[0] + ".txt"

        if os.path.exists(txt_path):
            continue

        with (
            open(srt_path, "r", encoding="utf-8", errors="ignore") as src,
            open(txt_path, "w", encoding="utf-8") as dst,
        ):
            for line in src:
                t = line.strip()
                if not t:
                    continue
                if t.isdigit():
                    continue
                if "-->" in t:
                    continue
                dst.write(t + "\n")

        print(f"Created: {txt_path}")


for root, _, files in os.walk("."):
    for fname in files:
        if fname.lower().endswith(".txt"):
            path = os.path.join(root, fname)

            with open(path, "r", encoding="utf-8", errors="ignore") as src:
                buffer = ""
                sentences = []

                for line in src:
                    buffer += line.strip() + " "
                    while "." in buffer:
                        idx = buffer.find(".")
                        sentence = buffer[: idx + 1].strip()
                        if sentence:
                            sentences.append(sentence)
                        buffer = buffer[idx + 1 :].lstrip()

                if buffer.strip():
                    sentences.append(buffer.strip())

            with open(path, "w", encoding="utf-8") as dst:
                for s in sentences:
                    dst.write(s + "\n")
