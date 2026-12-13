parc = [{"id":"001","type":"sever","etat":"neuf"},{"id":"001","type":"sever","etat":"en panne"}]
for e in parc :
    if e["etat"] =="en panne":
        print(e["id"])