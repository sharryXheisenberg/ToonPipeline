import typer
from rich import print as rprint
from .core import convert_json_to_toon
from .sources import load_from_file, load_from_api, load_from_stdin
from .llm_helpers import generate_llm_prompt, convert_dataset_for_training
from .utils import logger
from pathlib import Path

app = typer.Typer(help="🚀 Universal JSON → TOON Pipeline for LLM cost reduction", rich_markup_mode="rich")

@app.command("convert")
def convert(
    source: str = typer.Argument(..., help="JSON file path, API URL, or '-' for stdin"),
    output: str = typer.Option(None, "--output", "-o", help="Output .toon file (or stdout)"),
    api_method: str = typer.Option("GET", "--method"),
    llm_prompt: bool = typer.Option(False, "--llm-prompt", help="Also generate sample LLM prompt"),
    question: str = typer.Option("Analyze this data", "--question"),
    is_dataset: bool = typer.Option(False, "--dataset", help="Treat as JSONL dataset for training"),
):
    """Universal converter: file / API / stdin / dataset"""
    try:
        if source == "-":
            data = load_from_stdin()
        elif source.startswith(("http://", "https://")):
            data = load_from_api(source, api_method)
        elif is_dataset or Path(source).suffix == ".jsonl":
            convert_dataset_for_training(source, output or source.replace(".jsonl", ".toonl"))
            return
        else:
            data = load_from_file(source)

        toon_str = convert_json_to_toon(data)

        if output:
            Path(output).write_text(toon_str)
            rprint(f"✅ [green]TOON saved →[/green] {output}")
        else:
            print(toon_str)

        if llm_prompt:
            prompt = generate_llm_prompt(toon_str, question)
            prompt_file = Path(output).with_suffix(".prompt.md") if output else "sample_prompt.md"
            Path(prompt_file).write_text(prompt)
            rprint(f"📝 [blue]LLM prompt generated →[/blue] {prompt_file}")

        logger.info("Conversion successful | Token savings achieved for LLM!")

    except Exception as e:
        logger.error(f"❌ {e}")
        raise typer.Exit(1)

@app.command("batch")
def batch_convert(
    input_dir: str = typer.Argument(..., help="Folder containing JSON/JSONL files"),
    output_dir: str = typer.Option("toon_output", "--output-dir", "-o"),
):
    """Convert entire folder of JSON files"""
    from tqdm import tqdm
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)

    for json_file in tqdm(list(input_dir.glob("*.json")) + list(input_dir.glob("*.jsonl")), desc="Batch converting"):
        out_file = output_dir / json_file.with_suffix(".toon").name
        convert(str(json_file), str(out_file))
    rprint(f"✅ [bold green]Batch complete![/bold green] All files → {output_dir}")

if __name__ == "__main__":
    app()