# PORTALMENU-INJECT-001: Portalmenu injection target has no usable HTML body

## Error DSL

```log-error-dsl
{"category": "CONTRACT", "causes": "The target is empty, not HTML, or the injection call received an invalid content type.", "code": "PORTALMENU-INJECT-001", "doNot": ["Do not disable the control gate or CORS contract", "Do not put credentials in browser payloads"], "meaning": "Python/Node/PHP injection produced a tag but the target document could not be safely completed.", "owner": "semcod/portalmenu", "relatedEventTypes": ["error_raised"], "remediation": "Use inject_html on a text/html document; fall back to appending the tag; verify with wellman check and tests.", "schema": "wellmanifest.logs/error/v1", "severity": "ERROR", "title": "Portalmenu injection target has no usable HTML body", "verification": ["wellman check", "python3 -m pytest -q"], "version": 2}
```

## Situation

Python/Node/PHP injection produced a tag but the target document could not be safely completed.

## Safe resolution

1. U
2. s
3. e
4.  
5. i
6. n
7. j
8. e
9. c
10. t
11. _
12. h
13. t
14. m
15. l
16.  
17. o
18. n
19.  
20. a
21.  
22. t
23. e
24. x
25. t
26. /
27. h
28. t
29. m
30. l
31.  
32. d
33. o
34. c
35. u
36. m
37. e
38. n
39. t
40. ;
41.  
42. f
43. a
44. l
45. l
46.  
47. b
48. a
49. c
50. k
51.  
52. t
53. o
54.  
55. a
56. p
57. p
58. e
59. n
60. d
61. i
62. n
63. g
64.  
65. t
66. h
67. e
68.  
69. t
70. a
71. g
72. ;
73.  
74. v
75. e
76. r
77. i
78. f
79. y
80.  
81. w
82. i
83. t
84. h
85.  
86. w
87. e
88. l
89. l
90. m
91. a
92. n
93.  
94. c
95. h
96. e
97. c
98. k
99.  
100. a
101. n
102. d
103.  
104. t
105. e
106. s
107. t
108. s
109. .

## Verification

Run `wellman check` and the repository test suite.

## Do not

Do not bypass the control gate, CORS contract, or governed verification.
