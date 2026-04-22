from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

def generate_commentary(event: dict) -> str:
    prompt = build_prompt(event)
    result = generator(
        prompt,
        max_new_tokens=80,
        num_return_sequences=1,
        temperature=0.8,
        do_sample=True
    )
    return result[0]["generated_text"]

def build_prompt(event: dict) -> str:
    batsman = event.get("batsman", "the batsman")
    bowler  = event.get("bowler",  "the bowler")
    runs    = event.get("runs",    0)
    wicket  = event.get("wicket",  False)
    over    = event.get("over",    "0.1")

    if wicket:
        return (f"Cricket commentary: Over {over}. "
                f"{bowler} bowls and {batsman} is OUT! "
                f"What a delivery —")
    elif runs == 6:
        return (f"Cricket commentary: Over {over}. "
                f"{batsman} hits a massive SIX off {bowler}! "
                f"The crowd goes wild —")
    elif runs == 4:
        return (f"Cricket commentary: Over {over}. "
                f"FOUR! {batsman} drives {bowler} through the covers —")
    else:
        return (f"Cricket commentary: Over {over}. "
                f"{batsman} plays a shot off {bowler} for {runs} run(s) —")