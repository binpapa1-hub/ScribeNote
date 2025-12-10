# Universal Language Model Fine-tuning for Text Classification

## PDF 파일
- **파일명**: `Universal Language Model Fine-tuning for Text Classification-1801.06146v5.pdf`

## Abstract

state-of-the-art on many NLP tasks, these models Inductivetransferlearninghasgreatlyim- are trained from scratch, requiring large datasets, pacted computer vision, but existing ap- and days to converge. Research in NLP focused

---

## 전체 텍스트

Universal Language Model Fine-tuning for Text Classification
JeremyHoward∗ SebastianRuder∗
fast.ai InsightCentre,NUIGalway
UniversityofSanFrancisco AylienLtd.,Dublin
j@fast.ai sebastian@ruder.io
Abstract While Deep Learning models have achieved
state-of-the-art on many NLP tasks, these models
Inductivetransferlearninghasgreatlyim-
are trained from scratch, requiring large datasets,
pacted computer vision, but existing ap-
and days to converge.

Research in NLP focused
proachesinNLPstillrequiretask-specific
mostly on transductive transfer (Blitzer et al.,
modifications and training from scratch.
2007).

For inductive transfer, fine-tuning pre-
We propose Universal Language Model
trained word embeddings (Mikolov et al., 2013),
Fine-tuning(ULMFiT),aneffectivetrans-
a simple transfer technique that only targets a
fer learning method that can be applied to
model’sfirstlayer,hashadalargeimpactinprac-
anytaskinNLP,andintroducetechniques
tice and is used in most state-of-the-art models.
that are key for fine-tuning a language
Recent approaches that concatenate embeddings
model.

Our method significantly outper-
derivedfromothertaskswiththeinputatdifferent
forms the state-of-the-art on six text clas-
layers (Peters et al., 2017; McCann et al., 2017;
sification tasks, reducing the error by 18-
Peters et al., 2018) still train the main task model
24% on the majority of datasets.

Further-
from scratch and treat pretrained embeddings as
more, with only 100 labeled examples, it
fixedparameters,limitingtheirusefulness.
matches the performance of training from
In light of the benefits of pretraining (Erhan
scratch on 100× more data.

We open-
et al., 2010), we should be able to do better than
sourceourpretrainedmodelsandcode1.
randomlyinitializingtheremainingparametersof
our models.

However, inductive transfer via fine-
1 Introduction tuninghasbeenunsuccessfulforNLP(Mouetal.,
2016).

Dai and Le (2015) first proposed fine-
Inductive transfer learning has had a large impact
tuningalanguagemodel(LM)butrequiremillions
oncomputervision(CV).

AppliedCVmodels(in-
of in-domain documents to achieve good perfor-
cluding object detection, classification, and seg-
mance,whichseverelylimitsitsapplicability.
mentation) are rarely trained from scratch, but in-
WeshowthatnottheideaofLMfine-tuningbut
stead are fine-tuned from models that have been
our lack of knowledge of how to train them ef-
pretrained on ImageNet, MS-COCO, and other
fectivelyhasbeenhinderingwideradoption.

LMs
datasets(SharifRazavianetal.,2014;Longetal.,
overfit to small datasets and suffered catastrophic
2015a;Heetal.,2016;Huangetal.,2017).
forgettingwhenfine-tunedwithaclassifier.

Com-
TextclassificationisacategoryofNaturalLan-
paredtoCV,NLPmodelsaretypicallymoreshal-
guageProcessing(NLP)taskswithreal-worldap-
lowandthusrequiredifferentfine-tuningmethods.
plications such as spam, fraud, and bot detection
Weproposeanewmethod,UniversalLanguage
(JindalandLiu,2007;Ngaietal.,2011;Chuetal.,
ModelFine-tuning(ULMFiT)thataddressesthese
2012),emergencyresponse(Carageaetal.,2011),
issuesandenablesrobustinductivetransferlearn-
and commercial document classification, such as
ingforanyNLPtask,akintofine-tuningImageNet
forlegaldiscovery(Roitblatetal.,2010).
models: The same 3-layer LSTM architecture—
1http://nlp.fast.ai/ulmfit. with the same hyperparameters and no addi-
(cid:63)Equalcontribution.

Jeremyfocusedonthealgorithmde-
tionsotherthantuneddropouthyperparameters—
velopmentandimplementation,Sebastianfocusedontheex-
perimentsandwriting. outperforms highly engineered models and trans-
8102
yaM
32
]LC.sc[
5v64160.1081:viXra

ferlearningapproachesonsixwidelystudiedtext et al. (2017), and McCann et al. (2017) who use
classification tasks.

On IMDb, with 100 labeled languagemodeling,paraphrasing,entailment,and
examples, ULMFiT matches the performance of Machine Translation (MT) respectively for pre-
training from scratch with 10× and—given 50k training.

Specifically, Peters et al. (2018) require
unlabeledexamples—with100×moredata. engineered custom architectures, while we show
state-of-the-art performance with the same basic
Contributions Ourcontributionsarethefollow-
architectureacrossarangeoftasks.

InCV,hyper-
ing: 1) We propose Universal Language Model
columns have been nearly entirely superseded by
Fine-tuning(ULMFiT),amethodthatcanbeused
end-to-endfine-tuning(Longetal.,2015a).
to achieve CV-like transfer learning for any task
forNLP.2)Weproposediscriminativefine-tuning, Multi-task learning A related direction is
slanted triangular learning rates, and gradual multi-task learning (MTL) (Caruana, 1993).

This
unfreezing, novel techniques to retain previous istheapproachtakenbyRei(2017)andLiuetal.
knowledge and avoid catastrophic forgetting dur- (2018) who add a language modeling objective
ingfine-tuning. 3)Wesignificantlyoutperformthe to the model that is trained jointly with the main
state-of-the-art on six representative text classifi- task model.

MTL requires the tasks to be trained
cationdatasets,withanerrorreductionof18-24% fromscratcheverytime,whichmakesitinefficient
on the majority of datasets. 4) We show that our and often requires careful weighting of the task-
method enables extremely sample-efficient trans- specificobjectivefunctions(Chenetal.,2017).
fer learning and perform an extensive ablation
analysis. 5) We make the pretrained models and Fine-tuning Fine-tuninghasbeenusedsuccess-
ourcodeavailabletoenablewideradoption. fullytotransferbetweensimilartasks,e.g. inQA
(Min et al., 2017), for distantly supervised senti-
2 Relatedwork ment analysis (Severyn and Moschitti, 2015), or
MT domains (Sennrich et al., 2015) but has been
Transfer learning in CV Features in deep neu-
shown to fail between unrelated ones (Mou et al.,
ral networks in CV have been observed to tran-
2016).

Dai and Le (2015) also fine-tune a lan-
sition from general to task-specific from the first
guage model, but overfit with 10k labeled exam-
to the last layer (Yosinski et al., 2014).

For this
plesandrequiremillionsofin-domaindocuments
reason, most work in CV focuses on transferring
forgoodperformance.

Incontrast,ULMFiTlever-
the first layers of the model (Long et al., 2015b).
ages general-domain pretraining and novel fine-
SharifRazavianetal.(2014)achievestate-of-the-
tuning techniques to prevent overfitting even with
artresultsusingfeaturesofanImageNetmodelas
only 100 labeled examples and achieves state-of-
input to a simple classifier.

In recent years, this
the-artresultsalsoonsmalldatasets.
approach has been superseded by fine-tuning ei-
ther the last (Donahue et al., 2014) or several of
3 UniversalLanguageModelFine-tuning
the last layers of a pretrained model and leaving
theremaininglayersfrozen(Longetal.,2015a).

We are interested in the most general inductive
transfer learning setting for NLP (Pan and Yang,
Hypercolumns In NLP, only recently have
2010): Given a static source task T and any tar-
methods been proposed that go beyond transfer- S
get task T with T (cid:54)= T , we would like to im-
ring word embeddings.

The prevailing approach T S T
prove performance on T .

Language modeling
is to pretrain embeddings that capture additional T
canbeseenastheidealsourcetaskandacounter-
context via other tasks.

Embeddings at different
partofImageNetforNLP:Itcapturesmanyfacets
levels are then used as features, concatenated ei-
oflanguagerelevantfordownstreamtasks,suchas
ther with the word embeddings or with the in-
long-term dependencies (Linzen et al., 2016), hi-
putsatintermediatelayers.

Thismethodisknown
erarchical relations (Gulordava et al., 2018), and
as hypercolumns (Hariharan et al., 2015) in CV2
sentiment (Radford et al., 2017).

In contrast to
and is used by Peters et al. (2017), Peters et al.
tasks like MT (McCann et al., 2017) and entail-
(2018), Wieting and Gimpel (2017), Conneau
ment (Conneau et al., 2017), it provides data in
2AhypercolumnatapixelinCVisthevectorofactiva- near-unlimited quantities for most domains and
tionsofallCNNunitsabovethatpixel.

Inanalogy,ahyper-
languages.

Additionally, a pretrained LM can be
columnforawordorsentenceinNLPistheconcatenationof
embeddingsatdifferentlayersinapretrainedmodel. easily adapted to the idiosyncrasies of a target

13/02/2018 ulmfit_pretraining.html
13/02/2018 ulmfit_lm_fine-tuning.html13/02/2018 ulmfit_clas_fine-tuning.html
Softmax
layer Softmax Softmax
layer layer
Layer 3
Layer 3 Layer 3
Layer 2 Layer 2 Layer 2
Layer 1 Layer 1 Layer 1
Embedding Embedding Embedding
layer layer layer
The gold dollar or gold The best scene ever The bestscene ever
(a)LMpre-training (b)LMfine-tuning (c)Classifierfine-tuning
Figure1: ULMFiTconsistsofthreestages: a)TheLMistrainedonageneral-domaincorpustocapture
generalfeaturesofthelanguageindifferentlayers. b)ThefullLMisfine-tunedontargettaskdatausing
discriminative fine-tuning (‘Discr’) and slanted triangular learning rates (STLR) to learn task-specific
features. c)Theclassifierisfine-tunedonthetargettaskusinggradualunfreezing,‘Discr’,andSTLRto
preservelow-levelrepresentationsandadapthigh-levelones(shaded: unfreezingstages;black: frozen).
1/1 1/1 1/1
task, which we show significantly improves per- 3.1 General-domainLMpretraining
formance (see Section 5).

Moreover, language
An ImageNet-like corpus for language should be
modeling already is a key component of existing
large and capture general properties of language.
tasks such as MT and dialogue modeling.

For-
We pretrain the language model on Wikitext-103
mally, language modeling induces a hypothesis
(Merityetal.,2017b)consistingof28,595prepro-
spaceHthatshouldbeusefulformanyotherNLP
cessed Wikipedia articles and 103 million words.
tasks(VapnikandKotz,1982;Baxter,2000).

Pretraining is most beneficial for tasks with small
We propose Universal Language Model Fine- datasetsandenablesgeneralizationevenwith100
tuning (ULMFiT), which pretrains a language labeled examples.

We leave the exploration of
model(LM)onalargegeneral-domaincorpusand more diverse pretraining corpora to future work,
fine-tunes it on the target task using novel tech- but expect that they would boost performance.
niques.

The method is universal in the sense that While this stage is the most expensive, it only
itmeetsthesepracticalcriteria: 1)Itworksacross needs to be performed once and improves perfor-
tasksvaryingindocumentsize,number,andlabel manceandconvergenceofdownstreammodels.
type; 2) it uses a single architecture and training
3.2 TargettaskLMfine-tuning
process;3)itrequiresnocustomfeatureengineer-
ingorpreprocessing;and4)itdoesnotrequiread- No matter how diverse the general-domain data
ditionalin-domaindocumentsorlabels. used for pretraining is, the data of the target task
will likely come from a different distribution.

We
In our experiments, we use the state-of-the-
thus fine-tune the LM on data of the target task.
art language model AWD-LSTM (Merity et al.,
Givenapretrainedgeneral-domainLM,thisstage
2017a), a regular LSTM (with no attention,
convergesfasterasitonlyneedstoadapttotheid-
short-cut connections, or other sophisticated ad-
iosyncrasies of the target data, and it allows us to
ditions) with varioustuned dropout hyperparame-
trainarobustLMevenforsmalldatasets.

Wepro-
ters.

AnalogoustoCV,weexpectthatdownstream
posediscriminativefine-tuning andslantedtrian-
performance can be improved by using higher-
gularlearningratesforfine-tuningtheLM,which
performancelanguagemodelsinthefuture.
weintroduceinthefollowing.

ULMFiTconsistsofthefollowingsteps,which
we show in Figure 1: a) General-domain LM Discriminative fine-tuning As different layers
pretraining (§3.1); b) target task LM fine-tuning capture different types of information (Yosinski
(§3.2); and c) target task classifier fine-tuning et al., 2014), they should be fine-tuned to differ-
(§3.3).

Wediscusstheseinthefollowingsections. ent extents.

To this end, we propose a novel fine-

tuningmethod,discriminativefine-tuning3. the LR, cut is the iteration when we switch from
Instead of using the same learning rate for all increasingtodecreasingtheLR,pisthefractionof
layers of the model, discriminative fine-tuning al- thenumberofiterationswehaveincreasedorwill
lows us to tune each layer with different learning decrease the LR respectively, ratio specifies how
rates.

For context, the regular stochastic gradient muchsmallerthelowestLRisfromthemaximum
descent(SGD)updateofamodel’sparametersθat LR η , and η is the learning rate at iteration t.
max t
timesteptlookslikethefollowing(Ruder,2016): Wegenerallyusecut frac = 0.1,ratio = 32and
η = 0.01.
max
θ = θ −η·∇ J(θ) (1) STLRmodifiestriangularlearningrates(Smith,
t t−1 θ
2017) with a short increase and a long decay pe-
whereηisthelearningrateand∇ J(θ)isthegra-
θ riod, whichwefoundkeyforgoodperformance.5
dient with regard to the model’s objective func-
In Section 5, we compare against aggressive co-
tion.

For discriminative fine-tuning, we split the
sineannealing,asimilarschedulethathasrecently
parameters θ into {θ1,...,θL} where θl contains
been used to achieve state-of-the-art performance
the parameters of the model at the l-th layer and
inCV(LoshchilovandHutter,2017).6
Listhenumberoflayersofthemodel.

Similarly,
we obtain {η1,...,ηL} where ηl is the learning
rateofthel-thlayer.

The SGD update with discriminative fine-
tuningisthenthefollowing:
θl = θl −ηl ·∇ J(θ) (2)
t t−1 θl
We empirically found it to work well to first
choose the learning rate ηL of the last layer by
fine-tuning only the last layer and using ηl−1 =
ηl/2.6asthelearningrateforlowerlayers.

Slantedtriangularlearningrates Foradapting
its parameters to task-specific features, we would
Figure 2: The slanted triangular learning rate
like the model to quickly converge to a suitable
schedule used for ULMFiT as a function of the
region of the parameter space in the beginning
numberoftrainingiterations.
of training and then refine its parameters.

Using
the same learning rate (LR) or an annealed learn-
ing rate throughout training is not the best way
3.3 Targettaskclassifierfine-tuning
to achieve this behaviour.

Instead, we propose
Finally, for fine-tuning the classifier, we augment
slanted triangular learning rates (STLR), which
thepretrainedlanguagemodelwithtwoadditional
first linearly increases the learning rate and then
linear blocks.

Following standard practice for
linearly decays it according to the following up-
CV classifiers, each block uses batch normaliza-
dateschedule,whichcanbeseeninFigure2:
tion (Ioffe and Szegedy, 2015) and dropout, with
cut = (cid:98)T ·cut frac(cid:99) ReLU activations for the intermediate layer and a
(cid:40) softmax activation that outputs a probability dis-
t/cut, ift < cut
p = tribution over target classes at the last layer.

Note
1− t−cut , otherwise (3)
cut·(1/cutfrac−1) that the parameters in these task-specific classi-
1+p·(ratio−1) fier layers are the only ones that are learned from
η = η ·
t max ratio scratch.

Thefirstlinearlayertakesastheinputthe
pooledlasthiddenlayerstates.
where T is the number of training iterations4,
cut frac is the fraction of iterations we increase Concatpooling Thesignalintextclassification
tasksisoftencontainedinafewwords,whichmay
3 Anunrelatedmethodofthesamenameexistsfordeep
Boltzmannmachines(SalakhutdinovandHinton,2009). 5Wealsocreditpersonalcommunicationwiththeauthor.
4Inotherwords,thenumberofepochstimesthenumber 6WhileLoshchilovandHutter(2017)usemultipleanneal-
ofupdatesperepoch. ingcycles,wegenerallyfoundonecycletoworkbest.

occur anywhere in the document.

As input docu- Dataset Type #classes #examples
ments can consist of hundreds of words, informa-
TREC-6 Question 6 5.5k
tion may get lost if we only consider the last hid-
IMDb Sentiment 2 25k
den state of the model.

For this reason, we con-
Yelp-bi Sentiment 2 560k
catenate the hidden state at the last time step h
T
Yelp-full Sentiment 5 650k
ofthedocumentwithboththemax-pooledandthe
AG Topic 4 120k
mean-pooled representation of the hidden states
DBpedia Topic 14 560k
over as many time steps as fit in GPU memory
H = {h ,...,h }:
1 T
Table1: Textclassificationdatasetsandtaskswith
numberofclassesandtrainingexamples.
h = [h ,maxpool(H),meanpool(H)] (4)
c T
where[]isconcatenation.
are back-propagated to the batches whose hidden
Fine-tuningthetargetclassifieristhemostcrit-
states contributed to the final prediction.

In prac-
ical part of the transfer learning method.

Overly
tice, we use variable length backpropagation se-
aggressivefine-tuningwillcausecatastrophicfor-
quences(Merityetal.,2017a).
getting, eliminating the benefit of the information
capturedthroughlanguagemodeling;toocautious Bidirectionallanguagemodel Similartoexist-
fine-tuningwillleadtoslowconvergence(andre- ing work (Peters et al., 2017, 2018), we are not
sultant overfitting).

Besides discriminative fine- limited to fine-tuning a unidirectional language
tuning and triangular learning rates, we propose model.

Forallourexperiments,wepretrainbotha
gradualunfreezingforfine-tuningtheclassifier. forwardandabackwardLM.

Wefine-tuneaclas-
sifier for each LM independently using BPT3C
Gradualunfreezing Ratherthanfine-tuningall
andaveragetheclassifierpredictions.
layersatonce,whichriskscatastrophicforgetting,
weproposetograduallyunfreezethemodelstart- 4 Experiments
ing from the last layer as this contains the least
While our approach is equally applicable to se-
general knowledge (Yosinski et al., 2014): We
quencelabelingtasks,wefocusontextclassifica-
first unfreeze the last layer and fine-tune all un-
tiontasksinthisworkduetotheirimportantreal-
frozenlayersforoneepoch.

Wethenunfreezethe
worldapplications.
next lower frozen layer and repeat, until we fine-
tune all layers until convergence at the last itera-
4.1 Experimentalsetup
tion.

This is similar to ‘chain-thaw’ (Felbo et al.,
Datasets and tasks We evaluate our method on
2017), except that we add a layer at a time to the
sixwidely-studieddatasets,withvaryingnumbers
set of ‘thawed’ layers, rather than only training a
of documents and varying document length, used
singlelayeratatime.
by state-of-the-art text classification and transfer
While discriminative fine-tuning, slanted trian-
learning approaches (Johnson and Zhang, 2017;
gular learning rates, and gradual unfreezing all
McCann et al., 2017) as instances of three com-
are beneficial on their own, we show in Section
mon text classification tasks: sentiment analy-
5thattheycomplementeachotherandenableour
sis, question classification, and topic classifica-
methodtoperformwellacrossdiversedatasets.
tion.

We show the statistics for each dataset and
BPTT for Text Classification (BPT3C) Lan- taskinTable1.
guage models are trained with backpropagation
Sentiment Analysis For sentiment analysis, we
through time (BPTT) to enable gradient propa-
evaluateourapproachonthebinarymoviereview
gation for large input sequences.

In order to
IMDbdataset(Maasetal.,2011)andonthebinary
make fine-tuning a classifier for large documents
and five-class version of the Yelp review dataset
feasible, we propose BPTT for Text Classifica-
compiledbyZhangetal.(2015).
tion(BPT3C):Wedividethedocumentintofixed-
lengthbatchesofsizeb.

Atthebeginningofeach Question Classification We use the six-class
batch, the model is initialized with the final state version of the small TREC dataset (Voorhees and
of the previous batch; we keep track of the hid- Tice, 1999) dataset of open-domain, fact-based
den states for mean and max-pooling; gradients questionsdividedintobroadsemanticcategories.

Model Test Model Test
bDMI
CoVe(McCannetal.,2017) 8.2
6-CERT
CoVe(McCannetal.,2017) 4.2
oh-LSTM(JohnsonandZhang,2016) 5.9 TBCNN(Mouetal.,2015) 4.0
Virtual(Miyatoetal.,2016) 5.9 LSTM-CNN(Zhouetal.,2016) 3.9
ULMFiT(ours) 4.6 ULMFiT(ours) 3.6
Table2: Testerrorrates(%)ontwotextclassificationdatasetsusedbyMcCannetal.(2017).

AG DBpedia Yelp-bi Yelp-full
Char-levelCNN(Zhangetal.,2015) 9.51 1.55 4.88 37.95
CNN(JohnsonandZhang,2016) 6.57 0.84 2.90 32.39
DPCNN(JohnsonandZhang,2017) 6.87 0.88 2.64 30.58
ULMFiT(ours) 5.01 0.80 2.16 29.98
Table3: Testerrorrates(%)ontextclassificationdatasetsusedbyJohnsonandZhang(2017).

Topic classification For topic classification, we usedin(Merityetal.,2017a).
evaluateonthelarge-scaleAGnewsandDBpedia
ontologydatasetscreatedbyZhangetal.(2015).

Baselines and comparison models For each
task, we compare against the current state-of-the-
Pre-processing Weusethesamepre-processing art.

FortheIMDbandTREC-6datasets,wecom-
asinearlierwork(JohnsonandZhang,2017;Mc- pare against CoVe (McCann et al., 2017), a state-
Cann et al., 2017).

In addition, to allow the lan- of-the-art transfer learning method for NLP.

For
guage model to capture aspects that might be rel- the AG, Yelp, and DBpedia datasets, we com-
evant for classification, we add special tokens for pareagainstthestate-of-the-arttextcategorization
upper-casewords,elongation,andrepetition. methodbyJohnsonandZhang(2017).

Hyperparameters Weareinterestedinamodel
4.2 Results
thatperformsrobustlyacrossadiversesetoftasks.

Tothisend,ifnotmentionedotherwise,weusethe Forconsistency,wereportallresultsaserrorrates
same set of hyperparameters across tasks, which (lower is better).

We show the test error rates
we tune on the IMDb validation set.

We use on the IMDb and TREC-6 datasets used by Mc-
the AWD-LSTM language model (Merity et al., Cannetal.(2017)inTable2.

Ourmethodoutper-
2017a) with an embedding size of 400, 3 layers, formsboth CoVe, astate-of-the-arttransfer learn-
1150 hidden activations per layer, and a BPTT ingmethodbasedonhypercolumns,aswellasthe
batch size of 70.

We apply dropout of 0.4 to state-of-the-art on both datasets.

On IMDb, we
layers, 0.3 to RNN layers, 0.4 to input embed- reduce the error dramatically by 43.9% and 22%
dinglayers,0.05toembeddinglayers,andweight with regard to CoVe and the state-of-the-art re-
dropout of 0.5 to the RNN hidden-to-hidden ma- spectively.

Thisispromisingastheexistingstate-
trix.

The classifier has a hidden layer of size 50. of-the-art requires complex architectures (Peters
We use Adam with β = 0.7 instead of the de- etal.,2018),multipleformsofattention(McCann
1
fault β = 0.9 and β = 0.99, similar to (Dozat etal.,2017)andsophisticatedembeddingschemes
1 2
and Manning, 2017).

We use a batch size of 64, (JohnsonandZhang,2016),whileourmethodem-
a base learning rate of 0.004 and 0.01 for fine- ploys a regular LSTM with dropout.

We note
tuning the LM and the classifier respectively, and that the language model fine-tuning approach of
tunethenumberofepochsonthevalidationsetof Dai and Le (2015) only achieves an error of 7.64
each task7.

We otherwise use the same practices vs. 4.6 for our method on IMDb, demonstrating
thebenefitoftransferringknowledgefromalarge
7OnsmalldatasetssuchasTREC-6,wefine-tunetheLM ImageNet-like corpus using our fine-tuning tech-
onlyfor15epochswithoutoverfitting,whilewecanfine-tune
niques.

IMDb in particular is reflective of real-
longeronlargerdatasets.

Wefound50epochstobeagood
defaultforfine-tuningtheclassifier. world datasets: Its documents are generally a few

Figure 3: Validation error rates for supervised and semi-supervised ULMFiT vs. training from scratch
withdifferentnumbersoftrainingexamplesonIMDb,TREC-6,andAG(fromlefttoright).
paragraphs long—similar to emails (e.g for legal Pretraining IMDb TREC-6 AG
discovery) and online comments (e.g for commu-
Withoutpretraining 5.63 10.67 5.52
nitymanagement);andsentimentanalysisissimi-
Withpretraining 5.00 5.69 5.38
lartomanycommercialapplications,e.g. product
responsetrackingandsupportemailrouting.

Table 4: Validation error rates for ULMFiT with
On TREC-6, our improvement—similar as the
andwithoutpretraining.
improvements of state-of-the-art approaches—is
notstatisticallysignificant,duetothesmallsizeof
the 500-examples test set.

Nevertheless, the com-
a task with a small number of labels.

We evalu-
petitive performance on TREC-6 demonstrates
ate ULMFiT on different numbers of labeled ex-
that our model performs well across different
amplesintwosettings: onlylabeledexamplesare
datasetsizesandcandealwithexamplesthatrange
used for LM fine-tuning (‘supervised’); and all
from single sentences—in the case of TREC-6—
task data is available and can be used to fine-tune
toseveralparagraphsforIMDb.

Notethatdespite
the LM (‘semi-supervised’).

We compare ULM-
pretrainingonmorethantwoordersofmagnitude
FiT to training from scratch—which is necessary
lessdatathanthe7millionsentencepairsusedby
for hypercolumn-based approaches.

We split off
McCannetal.(2017),weconsistentlyoutperform
balanced fractions of the training data, keep the
theirapproachonbothdatasets.
validationsetfixed,andusethesamehyperparam-
We show the test error rates on the larger AG, etersasbefore.

WeshowtheresultsinFigure3.

DBpedia, Yelp-bi, and Yelp-full datasets in Table
On IMDb and AG, supervised ULMFiT with
3.

Our method again outperforms the state-of-
only 100 labeled examples matches the perfor-
the-art significantly.

On AG, we observe a simi-
manceoftrainingfromscratchwith10×and20×
larlydramaticerrorreductionby23.7%compared
more data respectively, clearly demonstrating the
to the state-of-the-art.

On DBpedia, Yelp-bi, and
benefit of general-domain LM pretraining.

If we
Yelp-full, we reduce the error by 4.8%, 18.2%,
allow ULMFiT to also utilize unlabeled exam-
2.0%respectively.
ples(50kforIMDb, 100kforAG),at100labeled
examples, we match the performance of training
5 Analysis
fromscratchwith50×and100×moredataonAG
Inordertoassesstheimpactofeachcontribution, and IMDb respectively.

On TREC-6, ULMFiT
weperformaseriesofanalysesandablations.

We significantlyimprovesupontrainingfromscratch;
run experiments on three corpora, IMDb, TREC- asexamplesareshorterandfewer,supervisedand
6,andAGthatarerepresentativeofdifferenttasks, semi-supervisedULMFiTachievesimilarresults.
genres,andsizes.

Forallexperiments,wesplitoff
Impact of pretraining We compare using no
10% of the training set and report error rates on
pretraining with pretraining on WikiText-103
this validation set with unidirectional LMs.

We
(Merity et al., 2017b) in Table 4.

Pretraining is
fine-tune the classifier for 50 epochs and train all
most useful for small and medium-sized datasets,
methodsbutULMFiTwithearlystopping.
which are most common in commercial applica-
Low-shot learning One of the main benefits of tions.

However, even for large datasets, pretrain-
transferlearningisbeingabletotrainamodelfor ingimprovesperformance.

LM IMDb TREC-6 AG Classifierfine-tuning IMDb TREC-6 AG
VanillaLM 5.98 7.41 5.76 Fromscratch 9.93 13.36 6.81
AWD-LSTMLM 5.00 5.69 5.38 Full 6.87 6.86 5.81
Full+discr 5.57 6.21 5.62
Table5: ValidationerrorratesforULMFiTwitha Last 6.49 16.09 8.38
vanillaLMandtheAWD-LSTMLM.

Chain-thaw 5.39 6.71 5.90
Freez 6.37 6.86 5.81
LMfine-tuning IMDb TREC-6 AG Freez+discr 5.39 5.86 6.04
Freez+stlr 5.04 6.02 5.35
NoLMfine-tuning 6.99 6.38 6.09
Freez+cos 5.70 6.38 5.29
Full 5.86 6.54 5.61
Freez+discr+stlr 5.00 5.69 5.38
Full+discr 5.55 6.36 5.47
Full+discr+stlr 5.00 5.69 5.38
Table 7: Validation error rates for ULMFiT with
differentmethodstofine-tunetheclassifier.

Table 6: Validation error rates for ULMFiT with
differentvariationsofLMfine-tuning.
of0.001and0.0001forthelastandallotherlayers
respectively for ‘Chain-thaw’ as in (Felbo et al.,
ImpactofLMquality Inordertogaugetheim-
2017),andalearningrateof0.001otherwise.

We
portanceofchoosinganappropriateLM,wecom-
showtheresultsinTable7.
pare a vanilla LM with the same hyperparame-
Fine-tuningtheclassifiersignificantlyimproves
ters without any dropout8 with the AWD-LSTM
over training from scratch, particularly on the
LM with tuned dropout parameters in Table 5.
small TREC-6. ‘Last’, the standard fine-tuning
Using our fine-tuning techniques, even a regular
method in CV, severely underfits and is never
LMreachessurprisinglygoodperformanceonthe
able to lower the training error to 0. ‘Chain-
larger datasets.

On the smaller TREC-6, a vanilla
thaw’ achieves competitive performance on the
LM without dropout runs the risk of overfitting,
smallerdatasets,butisoutperformedsignificantly
whichdecreasesperformance.
on the large AG. ‘Freez’ provides similar per-
ImpactofLMfine-tuning Wecomparenofine- formance as ‘Full’. ‘Discr’ consistently boosts
tuning against fine-tuning the full model (Erhan the performance of ‘Full’ and ‘Freez’, except
et al., 2010) (‘Full’), the most commonly used for the large AG.

Cosine annealing is competi-
fine-tuning method, with and without discrimi- tivewithslantedtriangularlearningratesonlarge
native fine-tuning (‘Discr’) and slanted triangular data, but under-performs on smaller datasets.

Fi-
learning rates (‘Stlr’) in Table 6.

Fine-tuning the nally, full ULMFiT classifier fine-tuning (bottom
LM is most beneficial for larger datasets. ‘Discr’ row)achievesthebestperformanceonIMDBand
and ‘Stlr’ improve performance across all three TREC-6andcompetitiveperformanceonAG.

Im-
datasetsandarenecessaryonthesmallerTREC-6, portantly, ULMFiTistheonlymethodthatshows
whereregularfine-tuningisnotbeneficial. excellent performance across the board—and is
thereforetheonlyuniversalmethod.

Impact of classifier fine-tuning We compare
training from scratch, fine-tuning the full model Classifier fine-tuning behavior While our re-
(‘Full’), only fine-tuning the last layer (‘Last’) sults demonstrate that how we fine-tune the clas-
(Donahueetal.,2014),‘Chain-thaw’(Felboetal., sifier makes a significant difference, fine-tuning
2017), and gradual unfreezing (‘Freez’).

We fur- for inductive transfer is currently under-explored
thermore assess the importance of discriminative in NLP as it mostly has been thought to be un-
fine-tuning (‘Discr’) and slanted triangular learn- helpful (Mou et al., 2016).

To better understand
ing rates (‘Stlr’).

We compare the latter to an thefine-tuningbehaviorofourmodel,wecompare
alternative, aggressive cosine annealing schedule thevalidationerroroftheclassifierfine-tunedwith
(‘Cos’) (Loshchilov and Hutter, 2017).

We use a ULMFiTand‘Full’duringtraininginFigure4.
learningrateηL = 0.01for‘Discr’,learningrates Onalldatasets,fine-tuningthefullmodelleads
to the lowest error comparatively early in train-
8Toavoidoverfitting,weonlytrainthevanillaLMclassi-
fierfor5epochsandkeepdropoutof0.4intheclassifier. ing, e.g. already after the first epoch on IMDb.

Given that transfer learning and particularly
fine-tuning for NLP is under-explored, many fu-
ture directions are possible.

One possible direc-
tionistoimprovelanguagemodelpretrainingand
fine-tuning and make them more scalable: for
ImageNet, predicting far fewer classes only in-
curs a small performance drop (Huh et al., 2016),
while recent work shows that an alignment be-
tween source and target task label sets is impor-
tant (Mahajan et al., 2018)—focusing on predict-
ing a subset of words such as the most frequent
ones might retain most of the performance while
speedinguptraining.

Languagemodelingcanalso
beaugmentedwithadditionaltasksinamulti-task
learningfashion(Caruana,1993)orenrichedwith
additional supervision, e.g. syntax-sensitive de-
pendencies(Linzenetal.,2016)tocreateamodel
that is more general or better suited for certain
downstream tasks, ideally in a weakly-supervised
Figure 4: Validation error rate curves for fine- mannertoretainitsuniversalproperties.
tuning the classifier with ULMFiT and ‘Full’ on Another direction is to apply the method to
IMDb,TREC-6,andAG(toptobottom). novel tasks and models.

While an extension to
sequence labeling is straightforward, other tasks
withmorecomplexinteractionssuchasentailment
The error then increases as the model starts to
or question answering may require novel ways to
overfit and knowledge captured through pretrain-
pretrain and fine-tune.

Finally, while we have
ing is lost.

In contrast, ULMFiT is more sta-
provided a series of analyses and ablations, more
ble and suffers from no such catastrophic forget-
studies are required to better understand what
ting;performanceremainssimilarorimprovesun-
knowledge a pretrained language model captures,
til late epochs, which shows the positive effect of
howthischangesduringfine-tuning, andwhatin-
thelearningrateschedule.
formationdifferenttasksrequire.

Impact of bidirectionality At the cost of train-
7 Conclusion
ingasecondmodel,ensemblingthepredictionsof
a forward and backwards LM-classifier brings a We have proposed ULMFiT, an effective and ex-
performance boost of around 0.5–0.7.

On IMDb tremely sample-efficient transfer learning method
welowerthetesterrorfrom5.30ofasinglemodel thatcanbeappliedtoanyNLPtask.

Wehavealso
to4.58forthebidirectionalmodel. proposedseveralnovelfine-tuningtechniquesthat
inconjunctionpreventcatastrophicforgettingand
6 Discussionandfuturedirections
enable robust learning across a diverse range of
tasks.

Our method significantly outperformed ex-
While we have shown that ULMFiT can achieve
isting transfer learning techniques and the state-
state-of-the-art performance on widely used text
of-the-art on six representative text classification
classification tasks, we believe that language
tasks.

We hope that our results will catalyze new
modelfine-tuningwillbeparticularlyusefulinthe
developmentsintransferlearningforNLP.
following settings compared to existing transfer
learning approaches (Conneau et al., 2017; Mc-
Acknowledgments
Cann et al., 2017; Peters et al., 2018): a) NLP for
non-Englishlanguages,wheretrainingdataforsu- Wethanktheanonymousreviewersfortheirvalu-
pervised pretraining tasks is scarce; b) new NLP able feedback.

Sebastian is supported by Irish
taskswherenostate-of-the-artarchitectureexists; ResearchCouncilGrantNumberEBPPG/2014/30
and c) tasks with limited amounts of labeled data and Science Foundation Ireland Grant Number
(andsomeamountsofunlabeleddata).

SFI/12/RC/2289.

References Bjarke Felbo, Alan Mislove, Anders Søgaard, Iyad
Rahwan,andSuneLehmann.2017.

Usingmillions
Jonathan Baxter. 2000.

A Model of Inductive Bias ofemojioccurrencestolearnany-domainrepresen-
Learning.

JournalofArtificialIntelligenceResearch tations for detecting sentiment, emotion and sar-
12:149–198. casm.

In Proceedings of the 2017 Conference on
Empirical Methods in Natural Language Process-
John Blitzer, Mark Dredze, and Fernando Pereira. ing.
2007.

Biographies, bollywood, boom-boxes
and blenders: Domain adaptation for sentiment
KristinaGulordava,PiotrBojanowski,EdouardGrave,
classification.

Annual Meeting-Association
Tal Linzen, and Marco Baroni. 2018.

Colorless
for Computational Linguistics 45(1):440.
green recurrent networks dream hierarchically.

In
https://doi.org/10.1109/IRPS.2011.5784441.

ProceedingsofNAACL-HLT2018.

Cornelia Caragea, Nathan McNeese, Anuj Jaiswal,
BharathHariharan,PabloArbela´ez,RossGirshick,and
Greg Traylor, Hyun-Woo Kim, Prasenjit Mitra,
JitendraMalik.2015.

Hypercolumnsforobjectseg-
DinghaoWu,AndreaHTapia,LeeGiles,BernardJ
mentationandfine-grainedlocalization.

InProceed-
Jansen,etal.2011.

Classifyingtextmessagesforthe
ings of the IEEE Conference on Computer Vision
haitiearthquake.

InProceedingsofthe8thinterna-
andPatternRecognition.pages447–456.
tional conference on information systems for crisis
responseandmanagement(ISCRAM2011).

Citeseer.

KaimingHe,XiangyuZhang,ShaoqingRen,andJian
Sun. 2016.

Deep Residual Learning for Image
Rich Caruana. 1993.

Multitask learning: A
Recognition.

In Proceedings of the IEEE Confer-
knowledge-based source of inductive bias.

In Pro-
enceonComputerVisionandPatternRecognition.
ceedings of the Tenth International Conference on
MachineLearning.

Gao Huang, Zhuang Liu, Kilian Q.

Weinberger, and
LaurensvanderMaaten.2017.

DenselyConnected
Zhao Chen, Vijay Badrinarayanan, Chen-Yu Lee, and
Convolutional Networks.

In Proceedings of CVPR
Andrew Rabinovich. 2017.

GradNorm: Gradient
2017.

NormalizationforAdaptiveLossBalancinginDeep
MultitaskNetworkspages1–10.

Minyoung Huh, Pulkit Agrawal, and Alexei A Efros.
2016.

What makes ImageNet good for transfer
ZiChu,StevenGianvecchio,HainingWang,andSushil
learning? arXivpreprintarXiv:1608.08614.

Jajodia. 2012.

Detecting automation of twitter ac-
counts: Are you a human, bot, or cyborg?

IEEE
Sergey Ioffe and Christian Szegedy. 2015.

Batch nor-
TransactionsonDependableandSecureComputing
malization: Accelerating deep network training by
9(6):811–824.
reducing internal covariate shift.

In International
ConferenceonMachineLearning.pages448–456.

AlexisConneau,DouweKiela,HolgerSchwenk,Lo¨ıc
Barrault, and Antoine Bordes. 2017.

Supervised
Learning of Universal Sentence Representations Nitin Jindal and Bing Liu. 2007.

Review spam de-
fromNaturalLanguageInferenceData.

InProceed- tection.

In Proceedings of the 16th international
ings of the 2017 Conference on Empirical Methods conferenceonWorldWideWeb.

ACM,pages1189–
inNaturalLanguageProcessing. 1190.

Andrew M.

Dai and Quoc V.

Le. 2015.

Semi- Rie Johnson and Tong Zhang. 2016.

Supervised and
supervised Sequence Learning.

Advances in Neu- semi-supervised text categorization using lstm for
ral Information Processing Systems (NIPS ’15) regionembeddings.

InInternationalConferenceon
http://arxiv.org/abs/1511.01432.

MachineLearning.pages526–534.

JeffDonahue,YangqingJia,OriolVinyals,JudyHoff- Rie Johnson and Tong Zhang. 2017.

Deep pyramid
man, Ning Zhang, Eric Tzeng, and Trevor Darrell. convolutional neural networks for text categoriza-
2014.

Decaf: A deep convolutional activation fea- tion.

InProceedingsofthe55thAnnualMeetingof
tureforgenericvisualrecognition.

InInternational theAssociationforComputationalLinguistics(Vol-
conferenceonmachinelearning.pages647–655. ume1: LongPapers).volume1,pages562–570.

Timothy Dozat and Christopher D.

Manning. 2017.

Tal Linzen, Emmanuel Dupoux, and Yoav Gold-
Deep Biaffine Attention for Neural Dependency berg. 2016.

Assessing the ability of lstms to
Parsing.

InProceedingsofICLR2017. learnsyntax-sensitivedependencies. arXivpreprint
arXiv:1611.01368.

Dumitru Erhan, Yoshua Bengio, Aaron Courville,
Pierre-AntoineManzagol,PascalVincent,andSamy LiyuanLiu,JingboShang,FrankXu,XiangRen,Huan
Bengio.2010.

Whydoesunsupervisedpre-training Gui, Jian Peng, and Jiawei Han. 2018.

Empower
help deep learning?

Journal of Machine Learning sequence labeling with task-aware neural language
Research11(Feb):625–660. model.

InProceedingsofAAAI2018.

Jonathan Long, Evan Shelhamer, and Trevor Darrell.

Neural Networks in NLP Applications?

Proceed-
2015a.

Fully convolutional networks for semantic ings of 2016 Conference on Empirical Methods in
segmentation.

In Proceedings of the IEEE Confer- NaturalLanguageProcessing.
ence on Computer Vision and Pattern Recognition.
pages3431–3440.

Lili Mou, Hao Peng, Ge Li, Yan Xu, Lu Zhang, and
ZhiJin.2015.

Discriminativeneuralsentencemod-
Mingsheng Long, Yue Cao, Jianmin Wang, and eling by tree-based convolution.

In Proceedings of
Michael I.

Jordan. 2015b.

Learning Transferable the2015ConferenceonEmpiricalMethodsinNat-
Features with Deep Adaptation Networks.

In Pro- uralLanguageProcessing.
ceedings of the 32nd International Conference on
EWTNgai,YongHu,YHWong,YijunChen,andXin
Machinelearning(ICML’15).volume37.

Sun. 2011.

The application of data mining tech-
niques in financial fraud detection: A classifica-
Ilya Loshchilov and Frank Hutter. 2017.

SGDR:
tionframeworkandanacademicreviewofliterature.

StochasticGradientDescentwithWarmRestarts.

In
ProceedingsoftheInternalConferenceonLearning
DecisionSupportSystems50(3):559–569.

Representations2017.

Sinno Jialin Pan and Qiang Yang. 2010.

A survey on
transferlearning.

IEEETransactionsonKnowledge
AndrewLMaas,RaymondEDaly,PeterTPham,Dan
andDataEngineering22(10):1345–1359.

Huang,AndrewYNg,andChristopherPotts.2011.

Learning word vectors for sentiment analysis.

In
MatthewEPeters,WaleedAmmar,ChandraBhagavat-
Proceedingsofthe49thAnnualMeetingoftheAsso-
ula, and Russell Power. 2017.

Semi-supervised se-
ciationforComputationalLinguistics: HumanLan-
quencetaggingwithbidirectionallanguagemodels.
guageTechnologies-Volume1.

AssociationforCom-
InProceedingsofACL2017.
putationalLinguistics,pages142–150.

MatthewEPeters, MarkNeumann, MohitIyyer, Matt
DhruvMahajan,RossGirshick,VigneshRamanathan, Gardner, Christopher Clark, Kenton Lee, and Luke
Kaiming He, Manohar Paluri, Yixuan Li, Ashwin Zettlemoyer. 2018.

Deep contextualized word rep-
Bharambe,andLaurensvanderMaaten.2018.

Ex- resentations.

InProceedingsofNAACL2018.
ploringtheLimitsofWeaklySupervisedPretraining
.

Alec Radford, Rafal Jozefowicz, and Ilya Sutskever.
2017.

Learningtogeneratereviewsanddiscovering
BryanMcCann,JamesBradbury,CaimingXiong,and sentiment. arXivpreprintarXiv:1704.01444.

RichardSocher.2017.

LearnedinTranslation:Con-
textualized Word Vectors.

In Advances in Neural Marek Rei. 2017.

Semi-supervised multitask learning
InformationProcessingSystems. forsequencelabeling.

InProceedingsofACL2017.

Herbert L Roitblat, Anne Kershaw, and Patrick Oot.

Stephen Merity, Nitish Shirish Keskar, and Richard
2010.

Document categorization in legal electronic
Socher. 2017a.

Regularizing and Optimiz-
discovery: computer classification vs. manual re-
ing LSTM Language Models. arXiv preprint
view.

Journal of the Association for Information
arXiv:1708.02182.

ScienceandTechnology61(1):70–80.

StephenMerity,CaimingXiong,JamesBradbury,and
Sebastian Ruder. 2016.

An overview of gradient
Richard Socher. 2017b.

Pointer Sentinel Mixture
descent optimization algorithms. arXiv preprint
Models.

In Proceedings of the International Con-
arXiv:1609.04747.
ferenceonLearningRepresentations2017.

Ruslan Salakhutdinov and Geoffrey Hinton. 2009.

Tomas Mikolov, Kai Chen, Greg Corrado, and Jeffrey
Deepboltzmannmachines.

InArtificialIntelligence
Dean. 2013.

Distributed Representations of Words
andStatistics.pages448–455.
and Phrases and their Compositionality.

In Ad-
vancesinNeuralInformationProcessingSystems.

Rico Sennrich, Barry Haddow, and Alexandra Birch.
2015.

Improving neural machine translation
Sewon Min, Minjoon Seo, and Hannaneh Hajishirzi. models with monolingual data. arXiv preprint
2017.

QuestionAnsweringthroughTransferLearn- arXiv:1511.06709.
ing from Large Fine-grained Supervision Data.

In
Proceedings of the 55th Annual Meeting of the As- Aliaksei Severyn and Alessandro Moschitti. 2015.
sociation for Computational Linguistics (Short Pa- UNITN: Training Deep Convolutional Neural Net-
pers). workforTwitterSentimentClassification.

Proceed-
ingsofthe9thInternationalWorkshoponSemantic
Takeru Miyato, Andrew M Dai, and Ian Good- Evaluation(SemEval2015)pages464–469.
fellow. 2016.

Adversarial training methods for
semi-supervised text classification. arXiv preprint AliSharifRazavian,HosseinAzizpour,JosephineSul-
arXiv:1605.07725. livan, andStefanCarlsson.2014.

Cnnfeaturesoff-
the-shelf: anastoundingbaselineforrecognition.

In
Lili Mou, Zhao Meng, Rui Yan, Ge Li, Yan Xu, ProceedingsoftheIEEEconferenceoncomputervi-
LuZhang,andZhiJin.2016.

HowTransferableare sionandpatternrecognition.pages806–813.

LeslieNSmith.2017.

Cyclicallearningratesfortrain-
ing neural networks.

In Applications of Computer
Vision (WACV), 2017 IEEE Winter Conference on.

IEEE,pages464–472.

Vladimir Naumovich Vapnik and Samuel Kotz. 1982.

Estimationofdependencesbasedonempiricaldata,
volume40.

Springer-VerlagNewYork.

EllenMVoorheesandDawnMTice.1999.

Thetrec-8
questionansweringtrackevaluation.

InTREC.vol-
ume1999,page82.

JohnWietingandKevinGimpel.2017.

RevisitingRe-
currentNetworksforParaphrasticSentenceEmbed-
dings.

InProceedingsofthe55thAnnualMeetingof
theAssociationforComputationalLinguistics(ACL
2017).

Jason Yosinski, Jeff Clune, Yoshua Bengio, and Hod
Lipson.2014.

Howtransferablearefeaturesindeep
neuralnetworks?

InAdvancesinneuralinformation
processingsystems.pages3320–3328.

Xiang Zhang, Junbo Zhao, and Yann LeCun. 2015.

Character-levelconvolutionalnetworksfortextclas-
sification.

In Advances in neural information pro-
cessingsystems.pages649–657.

Peng Zhou, Zhenyu Qi, Suncong Zheng, Jiaming Xu,
HongyunBao,andBoXu.2016.

Textclassification
improvedbyintegratingbidirectionallstmwithtwo-
dimensional max pooling.

In Proceedings of COL-
ING2016.

---

*이 리포트는 PDF에서 자동으로 추출된 텍스트를 기반으로 생성되었습니다.*
