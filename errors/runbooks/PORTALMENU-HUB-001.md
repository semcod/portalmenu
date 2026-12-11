# PORTALMENU-HUB-001: Portalmenu cannot reach PortalHub menu API

## Error DSL

```log-error-dsl
{"category": "RUNTIME", "causes": "PortalHub is stopped, the hub URL is wrong, or the browser blocks the cross-origin request.", "code": "PORTALMENU-HUB-001", "doNot": ["Do not disable the control gate or CORS contract", "Do not put credentials in browser payloads"], "meaning": "The widget could not fetch the read-only /api/menu contract from PortalHub.", "owner": "semcod/portalmenu", "relatedEventTypes": ["error_raised"], "remediation": "Start portalhub; verify /api/menu has CORS Access-Control-Allow-Origin; set data-portalmenu-hub to a reachable URL.", "schema": "wellmanifest.logs/error/v1", "severity": "ERROR", "title": "Portalmenu cannot reach PortalHub menu API", "verification": ["wellman check", "python3 -m pytest -q"], "version": 2}
```

## Situation

The widget could not fetch the read-only /api/menu contract from PortalHub.

## Safe resolution

1. S
2. t
3. a
4. r
5. t
6.  
7. p
8. o
9. r
10. t
11. a
12. l
13. h
14. u
15. b
16. ;
17.  
18. v
19. e
20. r
21. i
22. f
23. y
24.  
25. /
26. a
27. p
28. i
29. /
30. m
31. e
32. n
33. u
34.  
35. h
36. a
37. s
38.  
39. C
40. O
41. R
42. S
43.  
44. A
45. c
46. c
47. e
48. s
49. s
50. -
51. C
52. o
53. n
54. t
55. r
56. o
57. l
58. -
59. A
60. l
61. l
62. o
63. w
64. -
65. O
66. r
67. i
68. g
69. i
70. n
71. ;
72.  
73. s
74. e
75. t
76.  
77. d
78. a
79. t
80. a
81. -
82. p
83. o
84. r
85. t
86. a
87. l
88. m
89. e
90. n
91. u
92. -
93. h
94. u
95. b
96.  
97. t
98. o
99.  
100. a
101.  
102. r
103. e
104. a
105. c
106. h
107. a
108. b
109. l
110. e
111.  
112. U
113. R
114. L
115. .

## Verification

Run `wellman check` and the repository test suite.

## Do not

Do not bypass the control gate, CORS contract, or governed verification.
