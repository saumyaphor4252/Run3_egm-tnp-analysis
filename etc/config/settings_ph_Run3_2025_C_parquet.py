#!/usr/bin/env python
import os
import sys

# Add the parent directory to Python path for imports
if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../'))

#############################################################
########## General flags for running fitter
#############################################################
#flags = {
#    'doFit' : True,        # Essential: we want to fit
#    'doPlot': True,        # Essential: we want plots 
#    'doSyst': False,       # No systematics (data-only workflow)
#    'doMomCorr': False,    # No momentum corrections (data-only)
#    'doNomVsAlt': False,   # No nominal vs alternative (no MC)
#    'doFillTemplates': False, # No template filling needed
#}

#############################################################
########## Flags for specific ID working points 
#############################################################
# Define flags based on actual Parquet data columns
# Our Parquet files have columns: medium, tight, loose, etc.
flags = {
    # Actual working points available in Parquet data
    'passingCutBasedLoose'   : '(ph_cutBased >=1)',
    'passingCutBasedMedium'    : '(ph_cutBased >=2)',
    'passingCutBasedTight'    : '(ph_cutBased >=3',  # if available
    'passingMVAID_80' : '(ph_mvaID_WP80 == 1)',
    'passingMVAID_90' : '(ph_mvaID_WP90 == 1)',
}

#############################################################
########## samples definition  - preparing the samples
#############################################################
### For Parquet workflow, we use pre-computed histograms
try:
    import etc.inputs.tnpSampleDef as tnpSamples
except ImportError:
    # If running as standalone script, try without the etc prefix
    try:
        sys.path.append('../../')
        import inputs.tnpSampleDef as tnpSamples
    except ImportError:
        print("Warning: Could not import tnpSampleDef. Continuing with minimal sample definitions.")
        tnpSamples = None

#baseOutDir = 'results/Run3_2025_C/tnpEleID/'

# Since we're using pre-computed histograms from Parquet files,
# we define minimal sample structure for compatibility with --parquet mode
samplesDef = {
    'data'    : None,  # Will use pre-computed histograms from data Parquet
    'mcNom'   : None,  # Will use pre-computed histograms from MC Parquet
    'mcAlt'   : None,  # No alternative MC for now
    'tagSel'  : None,  # No tag selection MC for now
}

## tree on which to run (for compatibility)
tnpTreeDir = 'tnpEleIDs'

#############################################################
########## bining definition  [can be nD bining]  
#############################################################
# Use binning compatible with created histograms
biningDef = [
   { 'var' : 'ph_eta' , 'type': 'float', 'bins': [-2.5, -2.0, -1.566, -1.4442, -0.8, 0.0, 0.8, 1.4442, 1.566, 2.0, 2.5] },
   { 'var' : 'ph_pt' , 'type': 'float', 'bins': [20, 35, 50, 100, 200, 500] },
]

# Alternative: explicit bin ranges that match histogram creation
# This gives 11 pt bins  10 eta bins = 110 total bins (bin00 to bin109)

#############################################################
########## Cuts definition for all samples
#############################################################
### base cut - adapted for Parquet column names
#cutBase = 'tag_Ele_pt > 33 && abs(tag_Ele_eta) < 2.17'
cutBase = 'tag_Ele_pt > 33 && abs(tag_Ele_eta) < 2.17 && tag_Ele_cutBased == 3'

# Additional cuts per bin (can be used for systematic studies)
# Key = bin index (0-based), value = extra cut string combined with bin cut via &&
additionalCuts = {
  #  0: 'tag_Ele_pt > 45',
  #  1: 'tag_Ele_pt > 45',
  #  2: 'tag_Ele_pt > 45',
  #  3: 'tag_Ele_pt > 45',
  #  4: 'tag_Ele_pt > 45',
  #  5: 'tag_Ele_pt > 45',
  #  6: 'tag_Ele_pt > 45',
  #  7: 'tag_Ele_pt > 45',
  #  8: 'tag_Ele_pt > 45',
  #  9: 'tag_Ele_pt > 45',
}

#############################################################
########## fitting params to tune fit by hand if necessary
#############################################################
tnpParNomFit = [
    "meanP[-0.0,-5.0,5.0]","sigmaP[0.9,0.05,5.0]",
    "meanF[-0.1,-5.0,5.0]","sigmaF[0.9,0.05,5.0]",
    "acmsP[60.,30.,100.]","betaP[0.05,0.001,0.08]","gammaP[0.1, -2, 2]","peakP[90.0]",
    "acmsF[60.,30.,80.]","betaF[0.05,0.001,0.12]","gammaF[0.1, -2, 2]","peakF[90.0]",
    ]

tnpParAltSigFit = [
    "meanP[-0.0,-5.0,5.0]","sigmaP[1,0.7,6.0]","alphaP[2.0,1.2,3.5]" ,'nP[3,-5,5]',"sigmaP_2[1.5,0.5,6.0]","sosP[1,0.5,5.0]",
    "meanF[-0.0,-5.0,5.0]","sigmaF[2,0.7,15.0]","alphaF[2.0,1.2,3.5]",'nF[3,-5,5]',"sigmaF_2[2.0,0.5,6.0]","sosF[1,0.5,5.0]",
    "acmsP[60.,50.,75.]","betaP[0.04,0.01,0.06]","gammaP[0.1, 0.005, 1]","peakP[90.0]",
    "acmsF[60.,50.,75.]","betaF[0.04,0.01,0.06]","gammaF[0.1, 0.005, 1]","peakF[90.0]",
    ]

tnpParAltSigFit_addGaus = [
    "meanP[-0.0,-5.0,5.0]","sigmaP[1,0.7,6.0]","alphaP[2.0,1.2,3.5]" ,'nP[3,-5,5]',"sigmaP_2[1.5,0.5,6.0]","sosP[1,0.5,5.0]",
    "meanF[-0.0,-5.0,5.0]","sigmaF[2,0.7,6.0]","alphaF[2.0,1.2,3.5]",'nF[3,-5,5]',"sigmaF_2[2.0,0.5,6.0]","sosF[1,0.5,5.0]",
    "meanGF[80.0,70.0,100.0]","sigmaGF[15,5.0,125.0]",
    "acmsP[60.,50.,75.]","betaP[0.04,0.01,0.06]","gammaP[0.1, 0.005, 1]","peakP[90.0]",
    "acmsF[60.,50.,85.]","betaF[0.04,0.01,0.06]","gammaF[0.1, 0.005, 1]","peakF[90.0]",
    ]
         
#tnpParAltBkgFit = [
#    "meanP[-0.0,-5.0,5.0]","sigmaP[0.9,0.5,5.0]",
#    "meanF[-0.0,-5.0,5.0]","sigmaF[0.9,0.5,5.0]",
#    "alphaP[0.,-5.,5.]",
#    "alphaF[0.,-5.,5.]",
#    ]
tnpParAltBkgFit = [
     "meanP[-0.0,-5.0,5.0]","sigmaP[0.9,0.5,5.0]",
     "meanF[-0.0,-5.0,5.0]","sigmaF[0.7,0.5,3.0]",
   "alphaP[0.,-5.,5.]",
    "alphaF[0.,-5.,5.]",
 #    "c0P[0,-1,1]","c1P[0, -0.5,0.5]","c2P[0, -0.5,0.5]","c3P[0, -0.5,0.5]",
 #   "c0F[0, -1,1]","c1F[0, -0.5,0.5]","c2F[0, -0.8,0.8]","c3F[0, -0.5,0.5]",
 ]



#############################################################
########## Systematic settings
#############################################################
# For now, no systematic variations
systematicsDef = None

#############################################################
########## Parquet-specific configuration
#############################################################
# Configuration for the histogram creation phase from Parquet files
# Parquet file pattern for standalone histogram creator
parquet_pattern = '/eos/cms/store/group/phys_egamma/Run3_commissioning/config2_EGamma_Run3_2025_*_EGamma*_synchronous/*.parquet'

parquet_config = {
    'data_input_files': '/eos/cms/store/group/phys_egamma/Run3_commissioning/config_ph_EGamma_Run3_2025_*_EGamma*_synchronous/',
    'mc_input_files': '/eos/cms/store/group/phys_egamma/Run3_commissioning/config_ph_EGamma_Run3_2024_simulation_DY_NLO_synchronous',
    'output_dir': '/eos/user/m/mcampana/www/EGamma/Run3_SF/v3',
    'mass_range': [60, 120],       # Invariant mass range for TnP fits
    'n_mass_bins': 60,             # Number of mass bins in histograms
    # Note: flag_column will be determined dynamically based on working point
}

print("Configuration loaded for Run3 2025 D Parquet TnP analysis (Data + MC workflow)")
#print("Base output directory:", baseOutDir)
print("Data Parquet files:", parquet_config['data_input_files'])
print("MC Parquet files:", parquet_config['mc_input_files'])
print("Available flags:", list(flags.keys()))
eta_bins = len(biningDef[0]['bins'])-1
pt_bins = len(biningDef[1]['bins'])-1
total_bins = eta_bins * pt_bins
print("Binning:", eta_bins, "eta bins x", pt_bins, "pt bins =", total_bins, "total bins")
print("Note: Using pre-computed histograms from Parquet files (no ROOT trees)")
