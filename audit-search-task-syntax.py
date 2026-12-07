import json,re
j=json.load(open('re4-search-task-graphs.json'));p='/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea:EventGraph';s=j[p];n=0
for i,line in enumerate(s.splitlines(),1):
 clean=re.sub(r'"[^"\\]*(?:\\.[^"\\]*)*"','',line);n+=clean.count('(')-clean.count(')');print(i,n,line)
