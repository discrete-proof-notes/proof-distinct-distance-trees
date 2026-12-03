# A 13-vertex distinct-distance tree of diameter 93

[Original question / 原题](https://combinatorialpress.com/jcmcc-articles/volume-061/minimal-distinct-distance-trees/)

Calhoun, Ferland, Lister and Polhill ask in §4, Problem 5, for trees improving the finite upper bounds in their Table 1. At order 13 their interval was 80≤M(13)≤119. A subsequent public construction of Meng reduced the upper bound to 105. Here a tree with 12 positive integral edge lengths gives **80≤M(13)≤93**. The exact optimum is still open. [Original paper, §4](https://combinatorialpress.com/article/jcmcc/Volume%20061/vol-061-paper%203.pdf#page=23) · [Meng's published construction](https://github.com/lsmeng/leech-trees/blob/master/variants/RESULTS.md)

Vertices are numbered 0 through 12. Each triple gives the endpoints followed by the weight.

    (1,0,13) (2,1,15) (3,2,36) (4,3,6) (5,4,2) (1,8,3)
    (3,7,4) (6,12,9) (8,9,11) (9,10,20) (2,11,38) (8,12,21)

The graph is connected and has one fewer edge than vertices. Summing the weights on the unique path for each unordered pair gives every positive integer through 93 except

    1, 5, 7, 17, 19, 22, 23, 25, 26, 35, 43, 45, 50, 63, 76.

There are 93−15=78 distinct distances, equal to the number of pairs. The accompanying Python checker traverses the tree from every vertex and verifies the distinctness and diameter. AI-assisted construction for independent review.


## Reproduce

- `python batch3-tree-check.py`
