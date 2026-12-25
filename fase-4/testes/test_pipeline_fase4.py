import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import pipeline_fase4 as pf

DADOS = Path(__file__).resolve().parents[2]/"dados"/"admissoes.csv"

class TestFase4(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = pf.carregar(DADOS); cls.treino, cls.limiar, cls.teste = pf.safras(cls.b)
        m, cols = pf.modelo(); m.fit(cls.treino[cols], cls.treino.saiu_90)
        cls.limiar = cls.limiar.assign(prob=m.predict_proba(cls.limiar[cols])[:,1])
        cls.teste = cls.teste.assign(prob=m.predict_proba(cls.teste[cols])[:,1])
        cls.lims = pf.limiares(cls.limiar)
        cls.lim_g = pf.limiar_global(cls.limiar)
        cls.teste["faixa"] = pf.atribuir_faixa_global(cls.teste, cls.lim_g)
        cls.teste, cls.eq = pf.controle_estratificado(cls.teste)
    def test_populacao_e_janela(self):
        self.assertEqual(len(self.b), 8000)
        self.assertEqual(int(self.b.janela_completa_90.sum()), 7357)
        self.assertAlmostEqual(self.b.loc[self.b.janela_completa_90,"saiu_90"].mean(), .2470, places=3)
    def test_safras_disjuntas_e_embargo(self):
        self.assertEqual((len(self.treino), len(self.limiar), len(self.teste)), (2624, 2012, 2056))
        self.assertLessEqual(self.treino.data_admissao.max(), pf.TREINO_FIM)
        self.assertGreaterEqual(self.limiar.data_admissao.min(), pf.MODELO_CONGELADO)
        self.assertLess(self.limiar.data_admissao.max(), self.teste.data_admissao.min())
        # último rótulo de treino completa antes do congelamento
        self.assertLessEqual(pf.TREINO_FIM + pf.pd.Timedelta(days=90), pf.MODELO_CONGELADO)
    def test_faixa_salarial(self):
        self.assertEqual(list(pf.faixa_salarial(pf.pd.Series([1900,1901,2500,2501]))),
                         ["Até R$ 1.900","R$ 1.901-2.500","R$ 1.901-2.500","Acima de R$ 2.500"])
    def test_limiar_global_safra_anterior(self):
        self.assertLess(self.lim_g["p50"], self.lim_g["p80"])
        self.assertAlmostEqual(self.lim_g["p80"], .299, places=2)
        # limiar global concentra sinalização onde o risco absoluto é maior
        self.assertAlmostEqual((self.teste.faixa=="alta").mean(), .194, places=2)
        natal = self.teste[self.teste.campus=="Natal"]
        self.assertGreater((natal.faixa=="alta").mean(), .40)
    def test_oraculo_teto_do_sinal(self):
        met,_ = pf.metricas(self.teste.saiu_90, pf.risco_oraculo(self.teste), self.teste.data_admissao)
        self.assertAlmostEqual(met["auc"], .577, places=2)
        self.assertAlmostEqual(met["captura_top20"], .262, places=2)
    def test_preco_equalizar_cobertura(self):
        alt = pf.alternativas(self.teste, self.lims)
        self.assertAlmostEqual(alt["score_global"]["capturadas_por_100"], 11.24, places=1)
        self.assertAlmostEqual(alt["score_recorte"]["capturadas_por_100"], 10.26, places=1)
        self.assertGreater(alt["score_global"]["capturadas_por_100"],
                           alt["aleatoria_esperada"]["capturadas_por_100"])
    def test_controle_equilibrio(self):
        self.assertAlmostEqual(self.teste.controle.mean(), .20, places=2)
        # desvio por estrato é arredondamento de alocação exata (floor/ceil)
        esperado = self.eq.n*.2
        self.assertTrue(((self.eq.controle_n-esperado).abs() < 1).all())
    def test_manchetes(self):
        met,_ = pf.metricas(self.teste.saiu_90, self.teste.prob, self.teste.data_admissao)
        self.assertAlmostEqual(met["auc"], .577, places=2)
        self.assertAlmostEqual(met["captura_top20"], .262, places=2)
        self.assertLess(met["ece"], .03)
if __name__ == "__main__": unittest.main()
