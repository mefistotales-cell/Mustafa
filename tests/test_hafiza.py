import os
import unittest
from unittest import mock

from tools import ag, hafiza, sor


class FakePost:
    """ag.post_json yerine geçer; çağrıları kaydeder ve URL'ye göre hazır yanıt döndürür."""

    def __init__(self, responses):
        self.responses, self.calls = responses, []

    def __call__(self, url, body, headers, servis, timeout=300):
        self.calls.append({"url": url, "body": body, "headers": headers})
        for suffix, resp in self.responses.items():
            if url.endswith(suffix):
                return resp
        return {}


PROFILE = {"profile": {"static": [{"id": "1", "memory": "Kanal yemek tarifleri yapıyor"}],
                       "dynamic": [{"id": "2", "memory": "Yeni seri: 5 dakikada kahvaltı"}],
                       "buckets": {}}}
SEARCH = {"results": [
    {"id": "a", "memory": "Sayı içeren başlıklar 2 kat izlendi", "similarity": 0.9,
     "metadata": {"kaynak": "grok"}},
    {"id": "b", "chunk": "Rapor parçası", "similarity": 0.5, "metadata": {}},
    {"id": "c", "similarity": 0.1, "metadata": {}},
], "searchTime": 12}


@mock.patch.dict(os.environ, {"SUPERMEMORY_API_KEY": "k", "SUPERMEMORY_NAMESPACE": "kanal 1"}, clear=False)
class HafizaTest(unittest.TestCase):
    def test_save_sends_document(self):
        fake = FakePost({})
        with mock.patch.object(ag, "post_json", fake):
            hafiza.save("  metin  ", tur="rapor", kaynak="claude")
        call = fake.calls[0]
        self.assertEqual(call["url"], "https://api.supermemory.ai/ns/kanal%201/document")
        self.assertEqual(call["headers"]["Authorization"], "Bearer k")
        self.assertEqual(call["body"]["content"], "metin")
        self.assertEqual(call["body"]["metadata"], {"tur": "rapor", "kaynak": "claude"})

    def test_save_rejects_empty(self):
        with self.assertRaises(hafiza.yt.ApiError):
            hafiza.save("   ")

    def test_base_url_override(self):
        fake = FakePost({})
        with mock.patch.dict(os.environ, {"SUPERMEMORY_BASE_URL": "http://localhost:6767/"}), \
                mock.patch.object(ag, "post_json", fake):
            hafiza.search("x")
        self.assertEqual(fake.calls[0]["url"], "http://localhost:6767/ns/kanal%201/search")
        self.assertEqual(fake.calls[0]["body"]["searchMode"], "hybrid")

    def test_search_and_context(self):
        fake = FakePost({"/search": SEARCH, "/profile": PROFILE})
        with mock.patch.object(ag, "post_json", fake):
            hits = hafiza.search("başlık")
            ctx = hafiza.context("başlık")
        self.assertEqual([h["text"] for h in hits], ["Sayı içeren başlıklar 2 kat izlendi", "Rapor parçası"])
        self.assertIn("- Kanal yemek tarifleri yapıyor", ctx)
        self.assertIn("## Son gelişmeler", ctx)
        self.assertIn("2 kat izlendi _(kaynak: grok)_", ctx)


class SorTest(unittest.TestCase):
    def test_build_prompt(self):
        p = sor.build_prompt("Soru?", "hafıza", "rapor")
        self.assertLess(p.index("# Ortak hafıza"), p.index("# Ek dosya"))
        self.assertTrue(p.endswith("# Soru\nSoru?"))
        self.assertEqual(sor.build_prompt("S"), "# Soru\nS")

    def test_claude_request_and_text(self):
        fake = FakePost({"/messages": {"stop_reason": "end_turn", "content": [
            {"type": "thinking", "thinking": ""}, {"type": "text", "text": "Merhaba"}]}})
        with mock.patch.object(ag, "post_json", fake):
            self.assertEqual(sor.ask_claude("x"), "Merhaba")
        body = fake.calls[0]["body"]
        self.assertEqual(body["model"], "claude-opus-5-5")
        self.assertEqual(body["messages"], [{"role": "user", "content": "x"}])

    def test_claude_refusal(self):
        with mock.patch.object(ag, "post_json", FakePost({"/messages": {"stop_reason": "refusal", "content": []}})):
            with self.assertRaises(sor.yt.ApiError):
                sor.ask_claude("x")

    def test_openai_compatible(self):
        fake = FakePost({"/chat/completions": {"choices": [{"message": {"content": "Yanıt"}}]}})
        with mock.patch.dict(os.environ, {"XAI_API_KEY": "xk", "GROK_MODEL": "grok-test"}), \
                mock.patch.object(ag, "post_json", fake):
            self.assertEqual(sor.ask_grok("x"), "Yanıt")
            self.assertEqual(sor.ask_chatgpt("x"), "Yanıt")
        grok, gpt = fake.calls
        self.assertEqual(grok["url"], "https://api.x.ai/v1/chat/completions")
        self.assertEqual(grok["body"]["model"], "grok-test")
        self.assertEqual(grok["headers"]["Authorization"], "Bearer xk")
        self.assertEqual(gpt["url"], "https://api.openai.com/v1/chat/completions")
        self.assertEqual(grok["body"]["messages"][0]["role"], "system")


if __name__ == "__main__":
    unittest.main()
