import os

def main():
    # Define output directory, default to /output
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    
    # Text content for entry
    TEXT = "Inspired-By J'adore Kitchen Blend\nTotal: 10.0 g for one small 10.0 g bottle.\n\nTop Notes\n0.2 g Pear\n0.2 g Melon\n0.2 g Peach\n0.1 g Magnolia\n0.1 g Mandarin\n0.1 g Bergamot\n\nHeart Notes\n0.2 g Jasmine\n0.2 g Tuberose\n0.1 g Lily-of-the-Valley\n0.1 g Freesia\n0.1 g Rose\n0.1 g Orchid\n0.1 g Plum\n0.1 g Violet\n\nBase Notes\n0.2 g Musk\n0.2 g Vanilla\n0.1 g Cedar\n0.1 g Blackberry\n\nSolvent\n7.5 g Perfumer's Alcohol\n\nFirst, stir the base notes into the alcohol thoroughly. Next, add the heart notes and mix until smooth. Finally, incorporate the top notes and blend well.\n\nMacerate the mixture in a dark place for 14 days, shaking gently every 3 days to ensure even extraction.\n\nPerform a patch-test on your inner elbow and wait 24 hours to check for any irritation before full use."
    
    # Validate content length and non-emptiness
    content = TEXT + "\n"
    if not (1 <= len(content) <= 900 and content.strip()):
        raise ValueError("Content validation failed")
    
    # Ensure output directory exists
    os.makedirs(out_dir, exist_ok=True)
    
    # Write to primary output path
    entry_path = out_dir + os.sep + 'entry.txt'
    with open(entry_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    # Best-effort write to /output if different directory
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open(os.path.join('/output', 'entry.txt'), 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
    
    # Print output details
    print(f"Output path: {entry_path}")
    print(f"Character count: {len(content)}")

if __name__ == '__main__':
    main()