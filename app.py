import os
import json
from io import StringIO
import tempfile
from io import BytesIO

import pandas as pd
import gradio as gr
from openai import OpenAI

# Defaults
DEFAULT_LISTING_URL = "https://clutch.co/it-services/cloud"
DEFAULT_MODEL = "gpt-5"
DEFAULT_PROMPT = (
    "Go to {listing_url} and get the Top Cloud Consulting Companies. "
    "For each company listed, open their reviews and extract all available reviewer details "
    "in this structured format (either JSON array of objects or a pipe-separated table):\n\n"
    "cloud_company_name | reviewer_name | reviewer_designation | reviewer_company | provider_profile_url\n\n"
    "Return ONLY the JSON array or the pipe-separated table (no extra explanation)."
)


# ---------------- OpenAI Call ----------------
def call_openai_scrape(api_key: str, listing_url: str, model: str, custom_prompt: str):
    """Call OpenAI Responses API with the web_search tool."""
    if api_key:
        client = OpenAI(api_key=api_key)
    else:
        client = OpenAI()  # expects OPENAI_API_KEY env var

    # Build prompt
    if custom_prompt.strip():
        prompt = custom_prompt.replace("{listing_url}", listing_url)
    else:
        prompt = DEFAULT_PROMPT.format(listing_url=listing_url)

    try:
        resp = client.responses.create(
            model=model,
            tools=[{"type": "web_search"}],
            input=prompt,
        )
    except Exception as e:
        return {"error": f"OpenAI API call failed: {e}", "raw": ""}

    # Extract text from API response
    output_text = ""
    if getattr(resp, "output_text", None):
        output_text = resp.output_text
    else:
        parts = []
        for item in getattr(resp, "output", []) or []:
            if isinstance(item, dict):
                for c in item.get("content", []):
                    if isinstance(c, dict) and c.get("type") == "output_text":
                        parts.append(c.get("text", ""))
            elif isinstance(item, str):
                parts.append(item)
        output_text = "\n".join(parts).strip()

    return {"error": None, "raw": output_text}


# ---------------- Parsing ----------------
def parse_model_output_to_dataframe(raw_text: str) -> pd.DataFrame:
    """Try parsing raw_text into DataFrame dynamically (JSON, pipe-table, or CSV)."""
    raw_text = (raw_text or "").strip()
    if not raw_text:
        return pd.DataFrame()

    # JSON
    try:
        payload = json.loads(raw_text)
        if isinstance(payload, dict) and not isinstance(payload, list):
            for v in payload.values():
                if isinstance(v, list):
                    payload = v
                    break
        if isinstance(payload, list):
            return pd.DataFrame(payload)
    except Exception:
        pass

    # Pipe-separated
    lines = [ln for ln in raw_text.splitlines() if ln.strip()]
    if lines and "|" in lines[0]:
        try:
            s = "\n".join(lines)
            df = pd.read_csv(StringIO(s), sep="|", engine="python")
            df.columns = [c.strip() for c in df.columns]
            df = df.map(lambda v: v.strip() if isinstance(v, str) else v)
            return df
        except Exception:
            pass

    # CSV
    try:
        return pd.read_csv(StringIO(raw_text))
    except Exception:
        pass

    # Fallback
    return pd.DataFrame({"raw_output": [raw_text]})


# ---------------- Runner ----------------
def run_scrape(api_key: str, listing_url: str, model: str, custom_prompt: str):
    """Run scraping, return (df, raw_text, status)."""
    call_result = call_openai_scrape(api_key, listing_url, model, custom_prompt)
    if call_result.get("error"):
        return pd.DataFrame(), call_result.get("raw", ""), call_result["error"]

    raw_text = call_result.get("raw", "")
    df = parse_model_output_to_dataframe(raw_text)

    return df, raw_text, "Done ✅"


# ---------------- Download Helpers ----------------
def download_csv(df: pd.DataFrame):
    """Generate CSV file and return path for download."""
    if df is None or df.empty:
        return None
    tmpfile = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
    df.to_csv(tmpfile.name, index=False, encoding="utf-8")
    return tmpfile.name


def download_excel(df: pd.DataFrame):
    """Generate Excel file and return path for download."""
    if df is None or df.empty:
        return None
    tmpfile = tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx")
    df.to_excel(tmpfile.name, index=False, engine="openpyxl")
    return tmpfile.name


# ---------------- Gradio UI ----------------
with gr.Blocks(title="Clutch Reviews Scraper (Custom Prompt)") as demo:
    gr.Markdown("# Data Scraping with Custom Prompt & URL (OpenAI web_search + Custom Prompt)")

    with gr.Row():
        api_key_input = gr.Textbox(
            label="OpenAI API Key (optional - or set OPENAI_API_KEY env var)",
            placeholder="sk-...",
            type="password",
        )
        model_input = gr.Textbox(value=DEFAULT_MODEL, label="OpenAI Model", placeholder="gpt-4o-mini")

    listing_input = gr.Textbox(value=DEFAULT_LISTING_URL, label="Clutch listing URL")

    custom_prompt_input = gr.Textbox(
        label="Custom Prompt (use {listing_url} as placeholder for the URL)",
        placeholder="Enter custom instructions here...",
        lines=6,
    )

    with gr.Row():
        scrape_btn = gr.Button("Scrape")
        clear_btn = gr.Button("Clear")

    status = gr.Textbox(label="Status / Notes", interactive=False)
    raw_output = gr.Textbox(label="Raw model output", lines=12, interactive=False)

    df_output = gr.Dataframe(label="Parsed results (dynamic table)", interactive=False)

    with gr.Row():
        download_csv_btn = gr.DownloadButton("⬇️ Export CSV")
        download_excel_btn = gr.DownloadButton("⬇️ Export Excel")

    # Button actions
    scrape_btn.click(
        fn=run_scrape,
        inputs=[api_key_input, listing_input, model_input, custom_prompt_input],
        outputs=[df_output, raw_output, status],
        show_progress=True,
    )

    clear_btn.click(
        fn=lambda: (pd.DataFrame(), "", ""),
        inputs=None,
        outputs=[df_output, raw_output, status],
    )

    download_csv_btn.click(download_csv, inputs=df_output, outputs=download_csv_btn)
    download_excel_btn.click(download_excel, inputs=df_output, outputs=download_excel_btn)

    gr.Markdown(
        """
        **Notes**
        - You can fully customize the scraping prompt.  
        - Columns in the table adapt based on model output.  
        - After scraping, download results in **CSV** or **Excel** format.  
        - Running web-enabled OpenAI calls may incur usage costs.  
        """
    )

if __name__ == "__main__":
    demo.launch()
