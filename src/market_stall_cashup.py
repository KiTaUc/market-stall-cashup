import argparse,json
def close(cash,card,refunds,expenses,actual):
 expected=float(cash)+float(card)-float(refunds)-float(expenses); return {'expected':expected,'actual':float(actual),'difference':round(float(actual)-expected,2),'state':'ok' if float(actual)==expected else 'review'}
def main():
 p=argparse.ArgumentParser();p.add_argument('close');[p.add_argument('--'+k,required=True,type=float) for k in ('cash','card','refunds','expenses','actual')];x=p.parse_args();print(json.dumps(close(x.cash,x.card,x.refunds,x.expenses,x.actual),ensure_ascii=False))
if __name__=='__main__':main()
