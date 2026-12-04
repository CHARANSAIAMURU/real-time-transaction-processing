from core import *
TITLE='Real-time financial transaction processing platform'

def transactions(): return [{'id':'t1','account':'a','cents':1200},{'id':'t2','account':'a','cents':800},{'id':'t1','account':'a','cents':1200},{'id':'bad','account':'a','cents':-1},{'id':'t3','account':'b','cents':500}]

def demo(root):
    ledger=Ledger(root/'ledger.db'); statuses=[ledger.ingest(e) for e in transactions()]; totals=ledger.totals(); ledger.close(); ledger=Ledger(root/'ledger.db'); assert ledger.ingest(transactions()[0])=='duplicate'; assert ledger.totals()==totals; ledger.close(); assert totals=={'a':2000,'b':500} and statuses==['accepted','accepted','duplicate','dead-letter','accepted']; return {'statuses':statuses,'account_totals_cents':totals}
