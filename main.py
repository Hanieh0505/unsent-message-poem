import os
import sys

POEM = """The Unfinished

The drafts folder is a room with the lights on,
a drawer stuck halfway in the mahogany
where three years of silence gather like dust.
"I'm outside. I know it's late. I never stopped—"
It stays, because nothing was ever enough.

I have edited it more than any letter I’ve sent.
Some nights I change "never" to "haven't."
Some nights I take the period out,
letting the sentence spill like a gate unlatched,
the pulse of the cursor beating in the white.

You married in June. I saw the photos—
your hand on his shoulder, laughing at the rain.
I opened the draft in the taxi’s glare,
and my thumb remembered the weight of the words
long before my mind found the courage to look.

An unsent message doesn't fade. It ripens.
It is the truest sentence I own, heavy
with the weight of every word unsaid.
It grows truer every year I don't send it,

because the girl it was written for
isn't there anymore to read it wrong."""

def main():
    poem_len = len(POEM)
    print(poem_len)
    
    if not (1 <= poem_len <= 1000):
        sys.exit(1)
        
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    try:
        os.makedirs(output_dir, exist_ok=True)
    except PermissionError:
        # Fallback if /output is not writable and no env var set
        if output_dir == '/output':
            output_dir = './output'
            os.makedirs(output_dir, exist_ok=True)
        else:
            raise

    output_path = os.path.join(output_dir, 'entry.txt')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(POEM)
        f.write('\n')

if __name__ == "__main__":
    main()
