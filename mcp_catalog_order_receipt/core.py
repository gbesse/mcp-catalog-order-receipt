
def run(data):
    baseline, observed = data["baseline"], data["observed"]
    for sequence in (baseline, observed):
        if not isinstance(sequence,list) or len(sequence)>4096:
            raise ValueError("sequence")
        if any(not isinstance(item,str) or not item for item in sequence) or len(set(sequence))!=len(sequence):
            raise ValueError("names")
    before, after = set(baseline), set(observed)
    common_before = [name for name in baseline if name in after]
    common_after = [name for name in observed if name in before]
    return {
        "added": sorted(after-before), "removed": sorted(before-after),
        "common_order_changed": common_before != common_after,
        "shared_prefix": next((index for index,(a,b) in enumerate(zip(baseline,observed)) if a!=b),min(len(baseline),len(observed))),
    }
