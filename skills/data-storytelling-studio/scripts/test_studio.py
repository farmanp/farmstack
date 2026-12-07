import json,tempfile,unittest
from pathlib import Path
from studio import save,review,render,validate,fingerprint
from analyze import compare,profile

class Studio(unittest.TestCase):
    def setUp(self):
        self.d=dict(id='sample',question='Why?',headline='A comparison',audience='Readers',notes='PRIVATE_NOTE',next='Check',labels=['A','B'],
            sources=[dict(id='s',title='Example',url='https://example.org')],
            evidence=[dict(id='e',source='s',unit='minutes',method='Mean',limits='Two days',rows=[['City',1,2]])],
            findings=[dict(id='f',evidence='e',claim='Longer',alternative='Traffic')],
            views=[dict(id='v',finding='f',title='Time',type='change',annotation='')])
    def test_history(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'test.json'
            save(p,self.d,True)
            self.assertFalse(review(self.d))
            stale=json.loads(p.read_text())
            self.d['evidence'][0]['rows'][0][1]=5
            self.assertTrue(review(self.d))
            save(p,self.d)
            self.assertEqual(stale,json.loads(next((p.parent/'.test-history').glob('*')).read_text()))
            with self.assertRaises(ValueError):save(p,stale)
    def test_links(self):
        for g,k in [('views','finding'),('findings','evidence'),('evidence','source')]:
            x=self.d[g][0];old=x[k];x[k]='absent'
            with self.assertRaises(ValueError):validate(self.d)
            x[k]=old
    def test_input(self):
        for v in [None,True,'3',float('nan')]:
            self.d['evidence'][0]['rows'][0][1]=v
            with self.assertRaises(ValueError):validate(self.d)
    def test_reader(self):
        self.d['headline']='</script><script>bad()'
        html=render(self.d)
        self.assertNotIn('PRIVATE_NOTE',html)
        self.assertNotIn(self.d['headline'],html)
    def test_compare(self):
        rows=[dict(k=k,t=t,v=v) for k,t,v in [('x','a','0'),('x','a','4'),('x','b','3'),('x','b',''),('y','a','8')]]
        out=compare(rows,'k','t',['a','b'],'v','mean')
        self.assertEqual(out['rows'],[['x',2,3]])
        self.assertEqual(out['unmatched'],['y'])
        self.assertEqual(out['missing'],1)
        self.assertEqual(sum(profile(rows)['columns']['v']['bins']),4)

if __name__=='__main__':unittest.main()
