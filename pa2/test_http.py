from server import HTTPServer,Handler
from threading import Thread
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError
from unittest import TestCase
import re

class Flow(TestCase):
    def test_http(self):
        with HTTPServer(('127.0.0.1',0),Handler) as server:
            Thread(target=server.serve_forever,daemon=True).start()
            self.addCleanup(server.shutdown)
            url = 'http://127.0.0.1:%d/'%server.server_port
            def post(plan):
                data = urlencode(dict(p='grain0,sauce0',b='topping0',plan=plan))
                with urlopen(url,data.encode(),timeout=3) as r:
                    return r.read().decode()
            pick = lambda h:re.search('value="([0-9,]+)"',h)[1]
            first = pick(post(''))
            second = pick(post(first))
            result = post(second)
            self.assertIn('grain0 × 2',result)
            self.assertIn('sauce0 × 2',result)
            with self.assertRaises(HTTPError) as err:
                post('9999')
            self.assertEqual(err.exception.code,400)
            print('HTTP plan',second,'grain0 x2, sauce0 x2, invalid ID rejected')
