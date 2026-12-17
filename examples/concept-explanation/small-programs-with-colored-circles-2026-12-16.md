# Example: explaining concepts one small program at a time (2026-12-16)

Author, on storing it: "这个输出模式是比较好的example，存到agent rule里面的example部分" (English: "this output mode is a good example; store it in the example part of the agent rules").

## What the author asked for before this reply

- "我让你把概念圈起来，用带颜色的，不要一下子dump一堆文字" (English: "I asked you to circle the concepts, in color; do not dump a pile of text at once").
- "用一个一个小程序来说概念，最小最短的" (English: "explain the concepts with small programs, one at a time, the smallest and shortest").

## The exchange

Author: "下两个" (English: "the next two").

Reply, in order:

1. Text: "第 3 个：static type 和 dynamic type。"
2. Widget for concept 3.
3. Text: "第 4 个：final overrider。"
4. Widget for concept 4, code below.
5. Text: "下一个讲 slicing。"

## Widget for concept 4

```html
<h2 class="sr-only">r 的 static type 是 B，dynamic type 是 D，r.f() 执行 D::f，因为 f 是 virtual function，D::f 是 D 的 final overrider</h2>
<pre style="font-family:var(--font-mono);font-size:14px;line-height:2.2;margin:0 0 14px;color:var(--text-primary)">struct B { <span style="border:2px solid #D85A30;border-radius:999px;padding:0 6px">virtual</span> void f() { puts("B::f"); } };
struct D : B { <span style="border:2px solid #1D9E75;border-radius:999px;padding:0 6px">void f() override</span> { puts("D::f"); } };
D x;
B&amp; r = x;
<span style="border:2px solid #1D9E75;border-radius:999px;padding:0 6px">r.f();</span>  <span style="color:var(--text-muted)">// 输出 D::f</span></pre>
<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:13px">
<div style="border:0.5px solid var(--border-strong);border-radius:8px;padding:6px 12px;font-family:var(--font-mono)">r.f()</div>
<i class="ti ti-arrow-right" style="font-size:18px;color:var(--text-muted)" aria-hidden="true"></i>
<div style="border:2px solid #D85A30;border-radius:8px;padding:6px 12px;color:#993C1D">f 是 virtual</div>
<i class="ti ti-arrow-right" style="font-size:18px;color:var(--text-muted)" aria-hidden="true"></i>
<div style="border:2px solid #7F77DD;border-radius:8px;padding:6px 12px;color:#534AB7">看 dynamic type：D</div>
<i class="ti ti-arrow-right" style="font-size:18px;color:var(--text-muted)" aria-hidden="true"></i>
<div style="border:2px solid #1D9E75;border-radius:8px;padding:6px 12px;color:#0F6E56">执行 D::f</div>
</div>
<div style="margin-top:16px;font-size:14px;color:var(--text-primary)"><span style="border:2px solid #1D9E75;border-radius:999px;padding:0 8px;color:#0F6E56">final overrider</span> D 里最终生效的 f，即 D::f</div>
<div style="margin-top:10px;font-size:11px;color:var(--text-muted)">GCC 13.3 和 Clang 18.1 实测输出 D::f（置信等级-2）</div>
```

## Later correction (2026-12-17)

Author, after a reply that had only the example: "你只给了例子，没给文字描述；需要有一点文字描述" (English: "you gave only the example and no text description; a little text description is needed").

Author (2026-12-17): "我问你一个东西是什么的时候，先写文字定义再画图" (English: "when I ask what something is, first write the text definition, then draw the diagram").
