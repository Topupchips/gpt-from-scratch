# Build your own GPT that writes like you

From my reel: I built my own ChatGPT from zero and trained it on everything I've written. Here's how to make yours. Free, no install, about an hour.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Topupchips/gpt-from-scratch/blob/main/my_gpt.ipynb)

## The 5 moves

1. **Collect your text.** Captions, notes, essays, scripts. Put it all in one `.txt` file. Aim for 20,000+ characters.
2. **Open Google Colab.** Click the button above, then Runtime → Change runtime type → **T4 GPU**. Free GPU, nothing to install.
3. **Use nanoGPT.** Open source, by Andrej Karpathy (one of OpenAI's founding members). The whole model is ~330 lines.
4. **Hit train.** Watch the loss drop: ~4 is gibberish, ~2 is words, under 1 is sentences.
5. **Ask it to write like you.** Give it the start of a sentence and it finishes it in your style.

## What's in here

| File | What it does |
|---|---|
| `my_gpt.ipynb` | The whole thing, step by step. Just run the cells. |
| `prepare_me.py` | Turns your `.txt` into the numbers the model trains on (one number per character). |

## Honest notes

- It's a **character-level** model: it learns your spelling, slang and rhythm, not facts.
- With little text it memorises you (it'll repeat your real sentences). That's normal. Feed it more to get new sentences.
- Same core idea as ChatGPT (a transformer predicting the next token), just ~10 million parameters instead of hundreds of billions.
- Don't train on anything private you wouldn't want it to repeat.

Credits: [nanoGPT](https://github.com/karpathy/nanoGPT) by Andrej Karpathy (MIT).

Made by [@anshgotenks](https://instagram.com/anshgotenks). Tag me with what yours writes.
