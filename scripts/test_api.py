import json
from http.client import HTTPConnection
from threading import Thread
from unittest import TestCase
from serve import Handler, ThreadingHTTPServer, ROOT

class PantryAPI(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = ThreadingHTTPServer(('127.0.0.1',0),Handler)
        Thread(target=cls.s.serve_forever,daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.s.shutdown()
        cls.s.server_close()

    def post(self,pantry,profile=None,status=200):
        c=HTTPConnection(*self.s.server_address,timeout=3)
        self.addCleanup(c.close)
        c.request('POST','/api/recommend',json.dumps(dict(mode='pantry',pantry=pantry,profile=profile or {})))
        r=c.getresponse()
        self.assertEqual(r.status,status)
        return json.load(r).get('results')

    def test_conflict(self):
        self.assertEqual(self.post(['milk'],{'excluded':['milk']}),[])
        self.assertEqual(self.post(['milk'],{'avoidAllergens':['milk']}),[])

    def test_validation(self):
        self.post(['missing'],status=400)
        self.post(['milk'],{'avoidAllergens':['missing']},400)
        self.post(['milk']*700,status=413)
        self.assertEqual(self.post([]),[])

    def test_twenty_cases(self):
        cat=json.loads((ROOT/'catalog.json').read_text())
        ids=[p['id'] for p in cat['products']]
        rows={r['id']:{x['productId'] for x in r['ingredients']} for r in cat['recipes']}
        n=0
        for banned in ids[:20]:
            out=self.post(ids,{'excluded':[banned]})
            expected = {i for i,labels in rows.items() if banned not in labels}
            self.assertEqual(len(out), min(10,len(expected)))
            self.assertEqual(len({r['id'] for r in out}),len(out))
            for r in out:
                self.assertNotIn(banned,rows[r['id']])
                self.assertEqual(r['matches'],sorted(rows[r['id']]))
                n+=1
        print('Demo catalogue:',n,'validated cards')
