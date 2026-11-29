"""Train a static-sign baseline from a CSV: label + 64 features (63 landmarks + handedness)."""
import argparse,joblib,pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import GroupShuffleSplit
p=argparse.ArgumentParser();p.add_argument("--csv",required=True);p.add_argument("--output",default="models/static_sign_classifier.joblib");a=p.parse_args()
df=pd.read_csv(a.csv);features=[c for c in df if c.startswith("f_")];required={"label","signer_id"}
if not required.issubset(df):raise SystemExit("CSV needs label and signer_id columns")
split=GroupShuffleSplit(n_splits=1,test_size=.2,random_state=42);train,test=next(split.split(df[features],df.label,groups=df.signer_id))
model=RandomForestClassifier(n_estimators=300,class_weight="balanced",random_state=42,n_jobs=-1);model.fit(df.iloc[train][features],df.iloc[train].label)
print(classification_report(df.iloc[test].label,model.predict(df.iloc[test][features]),zero_division=0));Path(a.output).parent.mkdir(parents=True,exist_ok=True);joblib.dump(model,a.output)
