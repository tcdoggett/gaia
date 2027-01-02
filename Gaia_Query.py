# this script pulls Gaia data based on user-defined distance from the solar system and saves to a csv file

# current issue: get message from server when attempt to run recommending switch to programmatic access
# current issue: does not return any results when run

print("Initializing...")
import random
from astroquery.gaia import Gaia
import pandas as pd
# %%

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

# %%

print ("Logging into Gaia Archive")
username = input("Enter your Gaia username: ")
password = input("Enter your Gaia password: ")

Gaia.login(user=username, password=password)

pmin = input("Enter inner parallax in milliarcseconds - e.g. set to 770 or higher to include Proxima Centauri: ") 
pmax = input("Enter outer parallax in milliarcseconds - e.g. set to 40 to reach out to 25 parsecs from Sol: ")

print(f"Querying Gaia Data Release 4 for all stars with parallaxes between {pmin} and {pmax} milliarcseconds")
#query Gaia dataset for galactic longitude, latitude and parallax of stars within user-defined parallaxes
#will need to update to gaia data release 5 (gaiadr5) (eta 2030)

query = f"""
SELECT designation, l, b, parallax
FROM gaiadr4.gaia_source
WHERE parallax > {pmax} AND parallax < {pmin}
"""
# other parameters to add (verify name in DR4): phot_g_mean_mag, bp_rp, bp_g, g_rp, teff_gspphot, mh_gspphot, logg_gspphot

job = Gaia.launch_job_async(query)
table = job.get_results()
print("GAIA done")
#%%
#save the Gaia DR4 data to a CSV file
output_filename = "gaia_DR4_data.csv"
gaia_DR4_df = table.to_pandas()
gaia_DR4_df.to_csv(output_filename, index=False)
print(f"Data saved to {output_filename}")