#this script pulls Gaia data based on distance from Sol


print("Initializing...")
import random
from astroquery.gaia import Gaia

def get_random_quote():

    quotes = [
        "'My God, it's full of stars.' ~ final transmission of Commander David Bowman during EVA from Discovery One",
        "'We are all in the gutter, but some of us are looking at the stars.' ~ Oscar Wilde",
        "'The wonder is, not that the field of stars is so vast, but that man has measured it.' ~ Anatole France",
	    "'Nay, I swear by the places of the stars - and lo! that is verily a tremendous oath, if ye but knew' ~ Sura 56:75-76"
    ]
    return random.choice(quotes)

if __name__ == "__main__":
    print(get_random_quote())

# n.b. get following message:
# The archive web interface is performing poorly and recovery investigations are ongoing. Please consider using programmatic access: https://www.cosmos.esa.int/web/gaia-users/archive/programmatic-access
# need to revise code to use programmatic access instead of the web interface

# %%

pmin = input("Enter inner parallax in milliarcseconds - e.g. set to 770 or higher to include Proxima Centauri: ") 
pmax = input("Enter outer parallax in milliarcseconds - e.g. set to 40 to reach out to 25 parsecs from Sol: ")

# run and cached to date: n/a

print(f"Querying Gaia DR4 for all stars with parallaxes between {pmin} and {pmax} milliarcseconds")
#query Gaia dataset for galactic longitude, latitude and parallax of stars within user-defined parallaxes
#will need to update to gaia data release 5 when it comes out (NET 2030)

query = f"""
SELECT designation, l, b, parallax, phot_g_mean_flux, bp_rp, teff, mh, logg
FROM gaiadr4.gaia_source
WHERE parallax > {pmax} AND parallax < {pmin}
"""
job = Gaia.launch_job_async(query)
table = job.get_results()
print("Query of GAIA DR4 completed")

#%%
gaia_DR4_df = table.to_pandas()
gaia_DR4_df.to_csv("gaia_DR4_results.csv", index=False)