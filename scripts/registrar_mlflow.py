import csv
from pathlib import Path

import mlflow

RAIZ = Path(__file__).resolve().parent.parent
mlflow.set_tracking_uri(f"sqlite:///{(RAIZ / 'mlflow.db').as_posix()}")
mlflow.set_experiment("mini-copilot")

EXECUCOES = [
    {"nome": "v1", "csv": "logs/treino.csv", "passos": 8000,
     "validacao": "10% final do texto (arquivos misturados)",
     "checkpoint": "modelos/minigpt.pt"},
    {"nome": "v2", "csv": "logs/treino_v2.csv", "passos": 6000,
     "validacao": "repositorios separados (petclinic e windmill)",
     "checkpoint": "modelos/minigpt_v2.pt"},
    {"nome": "v3", "csv": "logs/treino_v3.csv", "passos": 4000,
     "validacao": "repositorios separados (petclinic e windmill)",
     "checkpoint": "modelos/minigpt_v3.pt"},
]

for e in EXECUCOES:
    with open(RAIZ / e["csv"], newline="") as f:
        linhas = list(csv.DictReader(f))
    primeira = linhas[0]

    with mlflow.start_run(run_name=e["nome"]):
        mlflow.set_tag("registro", "retroativo, a partir dos CSVs de treino")
        mlflow.log_params({
            "d": int(primeira["d"]), "T": int(primeira["T"]),
            "L": int(primeira["L"]), "h": int(primeira["h"]),
            "batch_size": int(primeira["batch_size"]),
            "passos": e["passos"], "otimizador": "AdamW",
            "lr_inicial": 1e-3, "scheduler": "cosseno", "seed": 1337,
            "validacao": e["validacao"],
        })
        for r in linhas:
            passo = int(r["step"])
            mlflow.log_metric("train_loss", float(r["train_loss"]), step=passo)
            mlflow.log_metric("val_loss", float(r["val_loss"]), step=passo)
        mlflow.log_metric("melhor_val_loss", min(float(r["val_loss"]) for r in linhas))
        mlflow.log_artifact(str(RAIZ / e["csv"]))
        ckpt = RAIZ / e["checkpoint"]
        if ckpt.exists():
            mlflow.log_artifact(str(ckpt), artifact_path="checkpoint")

runs = mlflow.search_runs(experiment_names=["mini-copilot"])
colunas = [c for c in runs.columns
           if c.startswith("params.") or c == "metrics.melhor_val_loss"
           or c == "tags.mlflow.runName"]
(RAIZ / "docs").mkdir(exist_ok=True)
runs[colunas].to_csv(RAIZ / "docs" / "mlflow_runs.csv", index=False)
print(runs[colunas].to_string())