# EGM Trigger SFs 2025

Git link: https://gitlab.cern.ch/cms-egamma/egm-tnp-analysis/-/tree/py3_parquet_integration?ref_type=heads

### Set up CMSSW
Needs `CMSSW_13` and over for python3 and easy parquet file handling
```
cmsrel CMSSW_13_3_0; cd CMSSW_13_3_0/src; cmsenv
git clone ssh://git@gitlab.cern.ch:7999/cms-egamma/egm-tnp-analysis.git -b py3_parquet_integration 
cd egm-tnp-analysis/
make 
```
- **Generic Help message check**
```
python3 tnpEGM_fitter.py --help
```

- Make the setting file as per your need `etc/config/settings_ele_Run3_2025_parquet.py`

### The different fitting steps
1. **Check and create binning**
```
python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --checkBins
python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --createBins
```

2. **Create the histograms with the different cuts... this is the longest step. Histograms will not be re-done later**
```
######## DATA ##########
python3 standalone_histogram_creator.py \
    --config etc/config/settings_ele_Run3_2025_Trigger_parquet.py \
    --flag passingHltEle30WPTightGsf \
    --output ./results/ --sample-type data \
    --analysis tnpEleTrig

######## MC ##########
python3 standalone_histogram_creator.py \
    --config etc/config/settings_ele_Run3_2025_Trigger_parquet.py \
	--flag passingHltEle30WPTightGsf \
	--sample-type mc \
	--pu-json /afs/cern.ch/user/p/pagaigne/public/pileup_jsons/2025/puWeights2025.json.gz \
	--analysis tnpEleTrig
```
3. **Fitting Steps**:
    - Nominal Fit
    ```
    python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --doFit --parquet
    ```

    - MC fit to constrain alternate signal parameters
    ```
    python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --doFit --mcSig --altSig --parquet 
    ```

    - Alternate signal fit
    ```
    python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --doFit  --altSig --parquet
    ```

    - Alternate background fit
    ```
    python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --doFit  --altBkg --parquet
    ```

    - Alternate signal + background fit (using constraints from previous fits)
    ```
    ## Generic command ##
    python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --doFit --iBin ib --parquet
    
    ## Find the bin to refit ##
    python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --checkBins > Bins.out
    
    ## Refit Bin 40 for eg ##
    python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py --flag passingHltEle30WPTightGsf --doFit --iBin 40 --parquet
    ```
4. **egm txt ouput file. Once all fits are fine, put everything in the egm format txt file**
```    
python3 tnpEGM_fitter.py etc/config/settings_ele_Run3_2025_Trigger_parquet.py  --flag passingHltEle30WPTightGsf --sumUp --parquet
```


### Additional Info:

Parquet file folders used:
- v1
```
#### Data ####
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025G_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025C_Data_PromptEGMNano-v2/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/ 
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025C_Data_PromptEGMNano_v2-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/ 
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025D_Data_PromptEGMNano-v2/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/ 
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025E_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/ 
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/ 
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/ 
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v2/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/ 
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025G_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/

```

- v2
```
#### Data ####
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025*_Data_PromptEGMNano*/TnP_auto_trigger_ntuples_HLTEle30_v2/merged/

#### MC ####
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025_MC_RunIII2024Summer24NanoAODv15/TnP_auto_trigger_ntuples_HLTEle30_v2/merged/
```


```
python3 count_parquet_events.py --pattern '/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025*_Data_PromptEGMNano*/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/*.parquet'
```


#### Output ###
```
/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025C_Data_PromptEGMNano-v2/TnP_auto_trigger_ntuples_HLTEle30_v1/merged
  merged_00000.parquet               5,224,188
  subtotal                           5,224,188

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025C_Data_PromptEGMNano_v2-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged
  merged_00000.parquet               3,244,871
  merged_00001.parquet               3,244,870
  subtotal                           6,489,741

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025D_Data_PromptEGMNano-v2/TnP_auto_trigger_ntuples_HLTEle30_v1/merged
  merged_00000.parquet               5,583,085
  subtotal                           5,583,085

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025E_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged
  merged_00000.parquet               4,824,148
  merged_00001.parquet               4,824,148
  subtotal                           9,648,296

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged
  merged_00000.parquet               4,510,315
  merged_00001.parquet               4,510,315
  merged_00002.parquet               4,510,313
  subtotal                          13,530,943

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged
  merged_00000.parquet               2,204,255
  subtotal                           2,204,255

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v2/TnP_auto_trigger_ntuples_HLTEle30_v1/merged
  merged_00000.parquet               2,358,303
  subtotal                           2,358,303

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025G_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v1/merged
  merged_00000.parquet               4,528,160
  merged_00001.parquet               4,528,160
  merged_00002.parquet               4,528,159
  subtotal                          13,584,479

combined total                      58,623,290
```



```
[ssaumya@lxplus940 egm-tnp-analysis]$ python3 count_parquet_events.py --pattern '/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025*_Data_PromptEGMNano*/TnP_auto_trigger_ntuples_HLTEle30_v2/merged/*.parquet'
Matched 17 parquet file(s)

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025C_Data_PromptEGMNano-v2/TnP_auto_trigger_ntuples_HLTEle30_v2/merged
  merged_00000.parquet               4,134,336
  subtotal                           4,134,336

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025C_Data_PromptEGMNano_v2-v1/TnP_auto_trigger_ntuples_HLTEle30_v2/merged
  merged_00000.parquet               3,063,473
  merged_00001.parquet               3,063,472
  subtotal                           6,126,945

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025D_Data_PromptEGMNano-v2/TnP_auto_trigger_ntuples_HLTEle30_v2/merged
  merged_00000.parquet               2,791,543
  merged_00001.parquet               2,791,542
  subtotal                           5,583,085

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025E_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v2/merged
  merged_00000.parquet               3,452,533
  merged_00001.parquet               3,452,533
  merged_00002.parquet               3,452,531
  subtotal                          10,357,597

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v2/merged
  merged_00000.parquet               4,215,311
  merged_00001.parquet               4,215,311
  merged_00002.parquet               4,215,310
  subtotal                          12,645,932

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v1/TnP_auto_trigger_ntuples_HLTEle30_v2/merged
  merged_00000.parquet               2,448,624
  subtotal                           2,448,624

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v2/TnP_auto_trigger_ntuples_HLTEle30_v2/merged
  merged_00000.parquet               2,451,490
  subtotal                           2,451,490

/eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025G_Data_PromptEGMNano-v1/TnP_auto_trigger_ntuples_HLTEle30_v2/merged
  merged_00000.parquet               3,565,711
  merged_00001.parquet               3,565,711
  merged_00002.parquet               3,565,711
  merged_00003.parquet               3,565,710
  subtotal                          14,262,843

combined total                      58,010,852
```

### Content 

```

ssaumya@lxplus953 egm-tnp-analysis]$ python3 show_parquet.py /eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v2/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/merged_00000.parquet

File: /eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v2/TnP_auto_trigger_ntuples_HLTEle30_v1/merged/merged_00000.parquet
Number of rows: 2358303
Number of row groups: 26
Number of columns: 37

Columns / Branches:
--------------------------------------------------------------------------------
PV_npvs                                                      uint8
event                                                        uint64
tag_Ele_pt                                                   float
tag_Ele_eta                                                  float
tag_Ele_mvaNoIso                                             float
tag_Ele_mvaIso                                               float
tag_Ele_cutBased                                             uint8
tag_Ele_r9                                                   float
el_pt                                                        float
el_eta                                                       float
el_charge                                                    int32
el_phi                                                       float
el_r9                                                        float
el_sieie                                                     float
el_fbrem                                                     float
el_convVeto                                                  bool
el_mvaIso_WP80                                               bool
el_mvaIso_WP90                                               bool
el_mvaIso_WPHZZ                                              bool
el_mvaNoIso_WP80                                             bool
el_mvaNoIso_WP90                                             bool
el_promptMVA                                                 float
el_cutBased                                                  uint8
el_miniPFRelIso_all                                          float
el_miniPFRelIso_chg                                          float
el_deltaEtaSC                                                float
run                                                          uint32
luminosityBlock                                              uint32
HLT_Ele30_WPTight_Gsf                                        bool
veto                                                         bool
fail                                                         bool
loose                                                        bool
medium                                                       bool
tight                                                        bool
promptMVA_medium                                             bool
promptMVA_tight                                              bool
pair_mass                                                    float
--------------------------------------------------------------------------------
```

```
[ssaumya@lxplus953 egm-tnp-analysis]$ python3 show_parquet.py /eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v2/TnP_auto_trigger_ntuples_HLTEle30_v2/merged/merged_00000.parquet

File: /eos/cms/store/group/phys_egamma/Run3_commissioning/Run3_2025F_Data_PromptEGMNano_v2-v2/TnP_auto_trigger_ntuples_HLTEle30_v2/merged/merged_00000.parquet
Number of rows: 2451490
Number of row groups: 26
Number of columns: 45

Columns / Branches:
--------------------------------------------------------------------------------
event                                                        uint64
luminosityBlock                                              uint32
run                                                          uint32
PV_npvs                                                      uint8
tag_Ele_pt                                                   float
tag_Ele_eta                                                  float
tag_Ele_mvaNoIso                                             float
tag_Ele_mvaIso                                               float
tag_Ele_cutBased                                             uint8
tag_Ele_r9                                                   float
el_pt                                                        float
el_eta                                                       float
el_charge                                                    int32
el_phi                                                       float
el_r9                                                        float
el_sieie                                                     float
el_fbrem                                                     float
el_convVeto                                                  bool
el_hoe                                                       float
el_eInvMinusPInv                                             float
el_dz                                                        float
el_dxy                                                       float
el_lostHits                                                  uint8
el_sip3d                                                     float
el_miniPFRelIso_all                                          float
el_miniPFRelIso_chg                                          float
el_pfRelIso03_all                                            float
el_pfRelIso03_chg                                            float
el_mvaIso_WP80                                               bool
el_mvaIso_WP90                                               bool
el_mvaIso_WPHZZ                                              bool
el_mvaNoIso_WP80                                             bool
el_mvaNoIso_WP90                                             bool
el_promptMVA                                                 float
el_cutBased                                                  uint8
el_deltaEtaSC                                                float
HLT_Ele30_WPTight_Gsf                                        bool
veto                                                         bool
fail                                                         bool
loose                                                        bool
medium                                                       bool
tight                                                        bool
promptMVA_medium                                             bool
promptMVA_tight                                              bool
pair_mass                                                    float
--------------------------------------------------------------------------------
```
