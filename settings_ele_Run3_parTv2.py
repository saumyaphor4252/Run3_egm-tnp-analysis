#############################################################
########## General settings
#############################################################
# flag to be Tested

flags = {
    "cutParTv2WPVL": 'el_parTScoreLL_prompt + el_parTScoreLL_tau > 0.618',
    "cutParTv2WPL": 'el_parTScoreLL_prompt + el_parTScoreLL_tau > 0.866',
    "cutParTv2WPM": 'el_parTScoreLL_prompt + el_parTScoreLL_tau > 0.955',
    "cutParTv2WPT": 'el_parTScoreLL_prompt + el_parTScoreLL_tau > 0.980',
    "cutParTv2WPVT": 'el_parTScoreLL_prompt + el_parTScoreLL_tau > 0.990',
}

baseOutDir = 'results/Run3_2024_parTv2/tnpEleID/'

#############################################################
########## samples definition  - preparing the samples
#############################################################
### samples are defined in etc/inputs/tnpSampleDef.py
### not: you can setup another sampleDef File in inputs
import etc.inputs.tnpSampleDef as tnpSamples
tnpTreeDir = 'tnpEleIDs'

samplesDef = {
    'data'   : None,
    'mcNom'  : None,
    #'mcAlt'  : tnpSamples.Run3_2024_parTv2['DY_amcatnloext'].clone(),
    'tagSel' : None,
}

## can add data sample easily

## set MC weight, can use several pileup rw for different data taking periods
#weightName = 'weights_data_Run2022_B-G.totWeight'
#weightName = 'weight'
#if not samplesDef['mcNom' ] is None: samplesDef['mcNom' ].set_weight(weightName)
#if not samplesDef['mcAlt' ] is None: samplesDef['mcAlt' ].set_weight(weightName)
#if not samplesDef['tagSel'] is None: samplesDef['tagSel'].set_weight(weightName)

#############################################################
########## bining definition  [can be nD bining]
#############################################################
biningDef = [
   { 'var' : 'el_eta' , 'type': 'float', 'bins': [-2.5,-2.0,-1.566,-1.4442, -0.8, 0.0, 0.8, 1.4442, 1.566, 2.0, 2.5] },
   { 'var' : 'el_pt' , 'type': 'float', 'bins': [10,20,35,50,100,500] },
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
# parquet_pattern = '/eos/cms/store/group/phys_egamma/Run3_commissioning/config2_EGamma_Run3_2025_*_EGamma*_synchronous/*.parquet'

parquet_config = {
    'data_input_files': '/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2024F_Data_Prompt/TnP_ntuples_ParTLL/merged/',
    'mc_input_files': '/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2024_MC_RunIII2024Summer24NanoAODv15/TnP_ntuples_ParTLL/merged/',
    'output_dir': '/eos/user/m/mcampana/www/EGamma/test_ju',
    'mass_range': [60, 120],       # Invariant mass range for TnP fits
    'n_mass_bins': 60,             # Number of mass bins in histograms
    # Note: flag_column will be determined dynamically based on working point
}

#############################################################
########## Cuts definition for all samples
#############################################################
### cut

cutBase   = 'tag_Ele_pt > 35 && abs(tag_Ele_eta) < 2.17 && tag_Ele_cutBased >= 3'

additionalCuts = None

#### or remove any additional cut (default)
#additionalCuts = None

#############################################################
########## fitting params to tune fit by hand if necessary
#############################################################
tnpParNomFit = [
    "meanP[-0.0,-5.0,5.0]","sigmaP[0.9,0.5,5.0]",
    "meanF[-0.0,-5.0,5.0]","sigmaF[0.9,0.5,5.0]",
    "acmsP[60.,50.,80.]","betaP[0.05,0.01,0.08]","gammaP[0.1, -2, 2]","peakP[90.0]",
    "acmsF[60.,50.,80.]","betaF[0.05,0.01,0.08]","gammaF[0.1, -2, 2]","peakF[90.0]",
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
         
tnpParAltBkgFit = [
    "meanP[-0.0,-5.0,5.0]","sigmaP[0.9,0.5,5.0]",
    "meanF[-0.0,-5.0,5.0]","sigmaF[0.9,0.5,5.0]",
    "alphaP[0.,-5.,5.]",
    "alphaF[0.,-5.,5.]",
    ]

