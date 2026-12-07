# Example: the requirements of one agent-assisted slide-making session (2026-12-07)

Reader: an agent that helps this author make slides. The file records what he asked for in one session, as an
example of how such work was set up. It is an example. It is no rule and no skill: nothing here binds another
deck unless the author says it again.

Author, on storing it: "顺便，把这批要求存到我的personal agents rule里面，作为一次agent assistend slides making的例子
（不要做成通用规则/skill），然后立即push" (English: "by the way, store this batch of requirements in my personal
agent rules as an example of one agent-assisted slides making (do not make it a general rule or a skill), then
push at once").

Words in square brackets inside a quotation replace a product or project name.

## The situation

The author prepares a 30-minute internal talk on a compiler project. A design document already holds the content.
The deck is a static page of 16:9 slides that a script generates. Until this session he had dictated the slides
one at a time, and the deck held a title page, a table of contents and the slides of two of its seven parts.

## The working mode he set

Author: "这个talk的slides，我改一下工作模式，不再说一个写一个，而是你根据我的doc，开一个subagent一次性先补全剩下的内容。
然后我要先提一些设计/排版要求，你也给我建议一些要求。" (English: "for the slides of this talk I change the working
mode: no longer one slide per order; instead you start a subagent that first fills in the remaining content in one
pass, on the basis of my doc. Then I want to state some design and layout requirements first, and you suggest some
requirements to me as well.")

The work then ran in three steps:

1. The assistant suggested requirements, and the author stated his own and ruled on the suggestions.
2. One subagent filled in every remaining part of the deck from the design document, under the merged requirements.
3. The subagent reported a list of pages (page number, title, the section of the document behind the page), so
   that the author corrects by page number.

## What the assistant suggested and how he ruled

The table gives the suggestions with the author's ruling. A row is one suggestion. The first column says whether
it concerns the content or the layout, the second states it, the third gives his ruling.

| Kind | Suggestion | Ruling |
|---|---|---|
| Content | One conclusion a page: the title is a sentence that states the page's point | accepted |
| Content | No paragraph copied from the document: a page holds its conclusion and one figure, abstract program or before/after comparison | accepted |
| Content | A page on an algorithm or an optimization goes in the order situation, symbols, example; the example is two programs side by side, before and after | accepted |
| Content | Every number comes from the project's page of record for the delivered version | accepted |
| Content | Two closing pages: one on limitations and unfinished work, one of details for reference | removed |
| Layout | A fixed grid, lower bounds for the font sizes, figures drawn again at the slide's size, one meaning a color, static pages | no ruling on the single points; see his words |

Author: "你的建议：前四条统一，第五条移除 "一页 limitations 和未完成的事（[项目里未完成的几项]），一页备查的细节（放在最后，
不讲）" 这个先不要。 你建议的版式要求：我不好严格描述，但是这个最终是要改做成pptx格式的。" (English: "your suggestions:
the first four stand; the fifth is removed: 'a page of limitations and unfinished things ([the project's unfinished
items]), a page of details for reference (at the end, not presented)', not for now. The layout requirements you
suggest: I cannot describe them strictly, but in the end this is to be made into the pptx format.")

## His own requirements

Author, in the same message: "talk时长：30min ；听众：一批是懂automated reasoning / lean /FV 但是对compiler / hardware
不太理解的，另一批是很懂[某编译器]和[某加速器硬件]，但是可能完全不懂形式化验证的。 slides kernel可以用短名，而且尽量使用
general ai infra里看得懂的名字（benchmark 柱状图保持用完整的名字）" (English: "length of the talk: 30 min; listeners:
one group knows automated reasoning, Lean and formal verification and understands little of compilers and
hardware; the other knows [a certain compiler] and [a certain accelerator's hardware] very well and may know
nothing at all of formal verification. On the slides the kernels may use short names, as far as possible names
that people of general AI infrastructure understand (the benchmark bar charts keep the full names).") A kernel is
here a compute routine of the project's benchmark.

Author, three minutes later: "然后一个要求是限制文字量，能用图表示清楚的尽量用图，不要到处塞一大堆文字。需要标注概念的地方
只用最短的词标注" (English: "then one requirement is to limit the amount of text: whatever a figure can show clearly
is shown by a figure as far as possible; do not stuff a pile of text everywhere. Where a notion needs a label, label
it with the shortest word alone.")

## The requirements as the subagent got them

1. One conclusion a page; the title is a sentence that states it.
2. Little text. Where a drawing can say a thing clearly, the drawing says it; beside its title a page holds one or
   two short lines at most.
3. A notion is marked by the shortest word that names it, placed at the thing in the drawing (a box, an arrow, a
   line). Legends and captions use the shortest words that stay unambiguous.
4. A page on an algorithm or an optimization goes in the order situation, symbols, example, with the before and
   the after program side by side.
5. Every number is the delivered version's number from the project's page of record, and only benchmark items as
   their sources hold them appear.
6. Thirty minutes: about 26 content slides. The subagent proposes the split over the parts and reports it.
7. Two groups of listeners: a page can be followed with the knowledge of one group alone. The central theorem is
   first said in plain words and then shown in the shape of its formal statement.
8. Benchmark items carry short names in the words of the wider field, with one table from each short name to the
   full name. The bar charts keep the full names, one panel a slide.
9. Made for a later pptx file: a slide is built from plain parts (a title, a few text lines, one picture or one
   code block), every drawing also stands as its own file, and the deck stays a static page in 16:9.

The assistant added three working conditions for the subagent:

- The pages that the author had dictated stay as they are, and the contents list and the part titles are his.
- Where the design document holds nothing for a slide, the author's placeholder stays and the report names the
  place; the subagent invents no content and no number.
- Every page is rendered to a picture and looked at before the commit; a text over another text, a line outside
  the page or a cut picture stops the commit.
