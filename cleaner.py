import sys 
from bibclean import *

def intake_file(fname):
    '''
    Obtains the bibfile

    Parameters
    ----------
    fname : str
        The name of the .bib file

    Returns
    -------
    List[str]
        The lines of the file
    '''
    with open(fname) as f:
        data = f.readlines()
    
    return data

def remove_dups(entries):
    '''
    Removes duplicate entries

    Parameters
    ----------
    entries : List[bibentry]
        The list of all bib entries

    Returns
    -------
    List[bibentry]
        A unique list of bib entries
    '''
    data = []
    for ent in entries:
        if ent not in data:
            data.append(ent)
    
    return data 

def main(infile):
    
    whole = intake_file(infile)
    entries = get_entries(whole)
    
    cleaned = remove_dups(entries)
    
    write_bib(cleaned, infile[:-4] + "_clean.bib")

if __name__ == "__main__":
    main(sys.argv[1])