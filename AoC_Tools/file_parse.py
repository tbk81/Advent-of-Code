def txt_parse(txt):
    with open(txt) as f:
        data = f.readlines()
        return [l.strip() for l in data]

