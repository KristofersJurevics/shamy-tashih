"""Detecting Mandarin pinyin typed without an input method.

A Chinese keyboard does not produce characters: an input method turns pinyin into
characters, and without it the same keys produce plain Latin letters. Those letters cannot
be turned back into characters without a dictionary and a language model, so this module
only recognises the case and says so: :func:`shamy_tashih.detect` returns a candidate with
``needs_ime=True`` and :func:`shamy_tashih.recover` leaves the text alone.
"""

from __future__ import annotations

#: The 414 standard Mandarin syllables without tones, from the published inventory in
#: danielwei0214/Mandarin-Chinese-Syllable-Dataset, which follows the usual Hanyu Pinyin
#: table.
SYLLABLES = frozenset(
    "a ai an ang ao ba bai ban bang bao bei ben beng bi bian biao bie "
    "bin bing bo bu ca cai can cang cao ce cei cen ceng cha chai chan "
    "chang chao che chen cheng chi chong chou chu chua chuai chuan "
    "chuang chui chun chuo ci cong cou cu cuan cui cun cuo da dai dan "
    "dang dao de dei den deng di dia dian diao die ding diu dong dou "
    "du duan dui dun duo e en eng er fa fan fang fei fen feng fo fou "
    "fu ga gai gan gang gao ge gei gen geng gong gou gu gua guai guan "
    "guang gui gun guo ha hai han hang hao he hei hen heng hm hng "
    "hong hou hu hua huai huan huang hui hun huo ji jia jian jiang "
    "jiao jie jin jing jiong jiu ju juan jue jun ka kai kan kang kao "
    "ke kei ken keng kong kou ku kua kuai kuan kuang kui kun kuo la "
    "lai lan lang lao le lei leng li lia lian liang liao lie lin ling "
    "liu lo long lou lu luan lun luo lv lve ma mai man mang mao me "
    "mei men meng mi mian miao mie min ming miu mo mou mu na nai nan "
    "nang nao ne nei nen neng ni nian niang niao nie nin ning niu "
    "nong nou nu nuan nun nuo nv nve o ou pa pai pan pang pao pei pen "
    "peng pi pian piao pie pin ping po pou pu qi qia qian qiang qiao "
    "qie qin qing qiong qiu qu quan que qun ran rang rao re ren reng "
    "ri rong rou ru rua ruan rui run ruo sa sai san sang sao se sen "
    "seng sha shai shan shang shao she shei shen sheng shi shou shu "
    "shua shuai shuan shuang shui shun shuo si song sou su suan sui "
    "sun suo ta tai tan tang tao te tei teng ti tian tiao tie ting "
    "tong tou tu tuan tui tun tuo wa wai wan wang wei wen weng wo wu "
    "xi xia xian xiang xiao xie xin xing xiong xiu xu xuan xue xun ya "
    "yan yang yao ye yi yin ying yo yong you yu yuan yue yun za zai "
    "zan zang zao ze zei zen zeng zha zhai zhan zhang zhao zhe zhei "
    "zhen zheng zhi zhong zhou zhu zhua zhuai zhuan zhuang zhui zhun "
    "zhuo zi zong zou zu zuan zui zun zuo "
    .split()
)

_LONGEST = max(len(syllable) for syllable in SYLLABLES)


def segments(text: str) -> bool:
    """True when ``text`` splits cleanly into Mandarin syllables and nothing else."""
    word = text.lower()
    if not word.isalpha() or not word.isascii():
        return False
    reachable = [True] + [False] * len(word)
    for start in range(len(word)):
        if not reachable[start]:
            continue
        for end in range(start + 1, min(start + _LONGEST, len(word)) + 1):
            if word[start:end] in SYLLABLES:
                reachable[end] = True
    return reachable[-1]


def looks_like_pinyin(text: str) -> bool:
    """True when every Latin word in ``text`` is a run of Mandarin syllables.

    Words that are ordinary English are usually syllable-shaped too (``banana`` is
    ``ba-na-na``), so this is a hint rather than a decision; the caller shows it as one
    possible reading of the line.
    """
    words = [word for word in text.replace("'", " ").split() if word]
    if not words:
        return False
    latin = [word for word in words if word.isascii() and word.isalpha()]
    if not latin:
        return False
    return all(segments(word) for word in latin)
