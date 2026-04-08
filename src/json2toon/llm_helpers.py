from .core import convert_json_to_toon

def generate_llm_prompt(toon_data: str, question: str = "Summarize this data for me.") -> str:
    return f"""You are an expert analyst. Use ONLY the following TOON data.

Data (TOON format - optimized for LLMs):
{toon_data}

Question: {question}
Answer (be concise and accurate):"""

def convert_dataset_for_training(input_path: str, output_path: str):
    """Convert JSONL dataset → TOONL (one TOON per line) for fine-tuning"""
    from .sources import load_from_file
    from tqdm import tqdm
    data = load_from_file(input_path)
    with open(output_path, "w") as f:
        for item in tqdm(data, desc="Converting dataset to TOONL"):
            f.write(convert_json_to_toon(item) + "\n")
    print(f"✅ Dataset converted: {output_path} (ready for LLM fine-tuning)")