campus = [
    {
        "blok": [
            {
                "floor": [
                    {
                        "class": [
                            {
                                "table": [
                                    {
                                        "students": [
                                            {'name': 'Yiğit', 'Age': 21, 'Adr': 'Ist'},
                                            {'name': 'Ali', 'Age': 22, 'Adr': 'Ist'},
                                            {'name': 'Mehmet', 'Age': 19, 'Adr': 'Ist'},
                                            {'name': 'Samet', 'Age': 20, 'Adr': 'Ist'}
                                        ]
                                    }
                                ]
                            }
                        ]
                    }
                ]
            }
        ]
    }
]

for c in campus:
  for b in c["blok"]:
    for f in b["floor"]:
      for cls in f["class"]:
        for t in cls["table"]:
          for s in t["students"]:
              x = s['name']
              print(x)
