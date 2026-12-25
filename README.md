# Calibration Certificate Assistant (Streamlit)

**Ask about calibration certificates without writing database queries.**

This project comes from the need to consult the data of calibration certificates without knowing the query language of the database that stores them. Its main value is direct access to the data from a chat, together with a panel that keeps the due dates of the reference standards in view.

The application is a prototype. A language model translates each question into a MongoDB aggregation pipeline, the application runs the pipeline and the chat shows the documents returned. A side panel reports the next or last due date among the reference standards used in the calibrations.

**Technologies:** Python, Streamlit, LangChain, OpenAI API (`gpt-4o`), MongoDB, LangSmith (optional tracing).

This is the first version, from August 2024. The second, [AIAgent_StructureDataManagement](https://github.com/alanslzrr/AIAgent_StructureDataManagement), from September 2024, keeps the same query generation and replaces the interface with a Flask API and a React client.

<p align="center">
  <img src="images/AgentAI.jpg" alt="Streamlit interface: a question about the groups of a certificate, the list of twelve measurement groups returned, and a side panel with the last expired standard" width="900">
</p>
<p align="center"><em>Question about the measurement groups of one certificate. A <a href="images/AgentAI.gif">recording</a> shows the same query.</em></p>

## How it works

1. `prompt.txt` describes the schema of the collection and `sample.txt` holds five example questions with their pipelines.
2. `src/query_generator.py` joins both files with the question and requests a JSON array from `gpt-4o` at temperature 0.
3. The answer is parsed with `json.loads` and passed to `collection.aggregate`.
4. The result is shown as returned by the database, without a written summary.

Each question makes one model call and is independent of the previous ones. `src/agent_setup.py` contains an experiment with a LangChain JSON agent that the application does not use. A [LangSmith trace](images/LangSmithExample.jpg) of one question from August 2024 shows 1,030 tokens and 1.70 s.

## Getting started

The application needs Python 3.11, a MongoDB server and an OpenAI API key. The certificates belong to a calibration laboratory and are not included. The code expects the database `calibration_database` and the collection `calibration_data`, with the schema in `prompt.txt`.

```bash
git clone https://github.com/alanslzrr/AIAgent_StructureDataManagementT.git
cd AIAgent_StructureDataManagementT
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # set MONGODB_URI and OPENAI_API_KEY; do not commit this file
streamlit run src/main.py   # from the repository root
```

## Limitations

- Generated pipelines run without validation, including stages that write, such as `$out`. The database user should be read-only.
- Due dates are compared as text in ISO format. With dates such as `12/31/2023`, as in the screenshot, upcoming dates are never detected.
- The accuracy of the generated pipelines has not been measured and there are no automated tests.
- OpenAI has announced the [shutdown of `gpt-4o`](https://developers.openai.com/api/docs/deprecations) for 14 January 2027. The model name is set in `src/query_generator.py`; a replacement model may also require `temperature=1` on the same line.

## Licence

The code is available under the [MIT Licence](LICENSE). It does not cover the certificate data and the laboratory logo shown in the images, or third-party libraries.
