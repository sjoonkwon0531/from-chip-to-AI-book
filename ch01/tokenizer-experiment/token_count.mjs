import { Tiktoken } from "js-tiktoken/lite";
import gpt2 from "js-tiktoken/ranks/gpt2";
import cl100k from "js-tiktoken/ranks/cl100k_base";
import o200k from "js-tiktoken/ranks/o200k_base";
import llama3Tokenizer from "llama3-tokenizer-js";
import llamaTokenizer from "llama-tokenizer-js";

const texts = {
  short: {
    en: "Please summarize the key points of this report in three lines.",
    zh: "请用三行总结这份报告的要点。",
    ko: "이 보고서의 핵심을 세 줄로 요약해 주세요.",
  },
  para: {
    en: "Semiconductors are the foundation of artificial intelligence. Every answer from an AI model is computed anew on chips in a data center. Therefore, longer questions require more computation and more electricity.",
    zh: "半导体是人工智能的基础。AI模型的每一个回答都是在数据中心的芯片上重新计算出来的。因此，问题越长，需要的计算和电力就越多。",
    ko: "반도체는 인공지능의 토대다. AI 모델의 답은 매번 데이터센터의 칩에서 새로 계산된다. 따라서 질문이 길수록 더 많은 계산과 전기가 필요하다.",
  },
};
const toks = {
  "GPT-2 (2019)": t => new Tiktoken(gpt2).encode(t),
  "GPT-4 (cl100k, 2023)": t => new Tiktoken(cl100k).encode(t),
  "GPT-4o (o200k, 2024)": t => new Tiktoken(o200k).encode(t),
  "Llama 2 (2023)": t => llamaTokenizer.encode(t, false, true),
  "Llama 3 (2024)": t => llama3Tokenizer.encode(t, { bos: false, eos: false }),
};
const out = {};
for (const [tk, f] of Object.entries(toks)) {
  out[tk] = {};
  for (const [k, v] of Object.entries(texts)) {
    out[tk][k] = {};
    for (const [lang, s] of Object.entries(v)) out[tk][k][lang] = f(s).length;
  }
}
console.log(JSON.stringify(out, null, 1));
// 쪼개진 모습 (짧은 문장, GPT-4o와 GPT-2)
const show = (enc, s) => enc.encode(s).map(id => enc.decode([id]));
for (const [name, r] of [["gpt2", gpt2], ["o200k", o200k]]) {
  const enc = new Tiktoken(r);
  for (const lang of ["en", "zh", "ko"]) console.log(name, lang, JSON.stringify(show(enc, texts.short[lang])));
}
for (const lang of ["en","zh","ko"]) console.log("chars", lang, [...texts.short[lang]].length, [...texts.para[lang]].length, "bytes", Buffer.byteLength(texts.para[lang]));
