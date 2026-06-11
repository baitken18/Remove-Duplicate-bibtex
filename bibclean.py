
class bibentry():
    def __init__(self, lines):
        bibinfo = lines[0]
        self.bibtype = bibinfo.split("{")[0][1:] #Removes the @ symbol
        self.bibkey = bibinfo.split("{")[1].strip()[:-1] #Removes the comma
        
        bibdeets = lines[1:-1]
        self.data = {d.split("=")[0].strip() : d.split("=")[1].strip(',\n') for d in bibdeets}
    
    def __eq__(self, other):
        return self.bibkey == other.bibkey
    
    def __repr__(self):
        header = f"@{self.bibtype}[{self.bibkey},\n".replace("[", "{")
        data = ''.join([f"    {k} = {v},\n" for (k,v) in zip(self.data.keys(), self.data.values())])
        
        return header + data[:-2] + "\n}"
    
def get_entries(file):
    '''
    Takes in a .bib file and separates out the entries

    Parameters
    ----------
    file : List[str]
        The lines of the bib file

    Returns
    -------
    List[bibentry]
        The list of bibentries in the file
    '''
    entries = []
    for i, line in enumerate(file):
        if line[0] == "@":
            start = i 
        if line.strip() == "}":
            end = i
            entries.append(bibentry(file[start:end + 1]))
    return entries

def write_bib(entries, outfile):
    '''
    Writes a bib file from a list of entries

    Parameters
    ----------
    entries : List[bibentry]
        The list containing all bibentries
    outfile : str
        Destination to write
    '''
    with open(outfile, "w") as f:
        for ent in entries:
            f.write(str(ent))
            f.write("\n\n")