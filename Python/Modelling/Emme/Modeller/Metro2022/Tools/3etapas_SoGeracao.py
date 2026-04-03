#!/usr/bin/python2.7
# -*- coding: cp1252 -*-
'''Script para executar a tres primeiras etapas - Geração de viagens, Distribuicao e divisao modal - do modelo 4 etapas.
TTC Engenharia de tráfego e de transportes
Eduardo Germani'''

import inro.modeller as _m
import inro.emme.desktop.app as _app
import time

class TresEtapas(_m.Tool()):
    anoescolhido = _m.Attribute(int)
    
    def page(self):
        pb = _m.ToolPageBuilder(self, title="Executa modelo de geracao de viagens",
                     description="Modelo de geracao de viagens",
                     branding_text="TTC")

        pb.add_select(tool_attribute_name="anoescolhido",
            title="Ano da projecao",
            keyvalues=[("2017",2017),("2020",2020),("2025",2025),
                       ("2030",2030),("2035",2035),("2040",2040)])

        return pb.render()

    def run(self):
        self.tool_run_msg = ""
        self(self.anoescolhido)
        self.tool_run_msg = _m.PageBuilder.format_info(
        	"Modelo executado com sucesso.")

    def __call__(self,anoescolhido):
        modeller = _m.Modeller()
        emmebank = modeller.emmebank
        scenarioATU = modeller.scenario

        #modeller = _m.Modeller()
        #emmebank = modeller.emmebank
        #scenarioATU = modeller.scenario

        # -----------
        # Painel de controle
        # -----------

        # vetores resultantes (517 zonas)
        matout = {
        "PBDT":"mo20","PBDE":"mo21","PBDO":"mo22","PBND":"mo23",
        "ABDT":"md20","ABDE":"md21","ABDO":"md22","ABND":"md23"}

        # vetores resultantes (2259 zonas) - se for mudar as matrizes aqui, tem que mudar tambem no input do modelo de distribuicao
        matfinal = {
        "PBDT":"mo25","PBDE":"mo26","PBDO":"mo27","PBND":"mo28",
        "ABDT":"md25","ABDE":"md26","ABDO":"md27","ABND":"md28"}

        # fatores conversao 3h->1h
        fat3p1 = {
        "PBDT":0.391,"PBDE":0.752,"PBDO":0.248,"PBND":0.537,
        "ABDT":0.391,"ABDE":0.752,"ABDO":0.248,"ABND":0.537}

        # fatores conversao PA->OD
        fatPAOD = {
        "PBDT":"mo50","PBDE":"mo51","PBDO":"mo52","PBND":"ms1",
        "ABDT":"md50","ABDE":"md51","ABDO":"md52","ABND":"ms1"}

        # fatores rezoneamento (517 -> 2259)
        fatrezon = {
        "Zon517":"mo17",
        "PorcOrig":"mo18",
        "PorcDest":"md18"}

        # modelos
        modelos_prod=("PBDT","PBDE","PBDO","PBND")
        modelos_atra=("ABDT","ABDE","ABDO","ABND")
        modelos = modelos_prod+modelos_atra

        # clusters
        clustersnum=(0)

        # variaveis explicativas projetadas
        POP   ={2017:"mo79",2020:"mo100",2025:"mo120",2030:"mo140",2035:"mo160",2040:"mo180"}
        POPA  ={2017:"mo80",2020:"mo101",2025:"mo121",2030:"mo141",2035:"mo161",2040:"mo181"}
        POPB  ={2017:"mo81",2020:"mo102",2025:"mo122",2030:"mo142",2035:"mo162",2040:"mo182"}
        POPC  ={2017:"mo82",2020:"mo103",2025:"mo123",2030:"mo143",2035:"mo163",2040:"mo183"}
        POPAB ={2017:"mo83",2020:"mo104",2025:"mo124",2030:"mo144",2035:"mo164",2040:"mo184"}
        POPDE ={2017:"mo84",2020:"mo105",2025:"mo125",2030:"mo145",2035:"mo165",2040:"mo185"}
        POPCDE={2017:"mo85",2020:"mo106",2025:"mo126",2030:"mo146",2035:"mo166",2040:"mo186"}
        RFAM  ={2017:"mo87",2020:"mo107",2025:"mo127",2030:"mo147",2035:"mo167",2040:"mo187"}
        RPC   ={2017:"mo88",2020:"mo108",2025:"mo128",2030:"mo148",2035:"mo168",2040:"mo188"}
        EMP   ={2017:"mo89",2020:"mo109",2025:"mo129",2030:"mo149",2035:"mo169",2040:"mo189"}
        EMPS  ={2017:"mo90",2020:"mo110",2025:"mo130",2030:"mo150",2035:"mo170",2040:"mo190"}
        EMPT  ={2017:"mo91",2020:"mo111",2025:"mo131",2030:"mo151",2035:"mo171",2040:"mo191"}
        MAT   ={2017:"mo92",2020:"mo112",2025:"mo132",2030:"mo152",2035:"mo172",2040:"mo192"}
        MPAR  ={2017:"mo93",2020:"mo113",2025:"mo133",2030:"mo153",2035:"mo173",2040:"mo193"}
        MPUB  ={2017:"mo94",2020:"mo114",2025:"mo134",2030:"mo154",2035:"mo174",2040:"mo194"}
        MCRE  ={2017:"mo95",2020:"mo115",2025:"mo135",2030:"mo155",2035:"mo175",2040:"mo195"}
        M1GRAU={2017:"mo96",2020:"mo116",2025:"mo136",2030:"mo156",2035:"mo176",2040:"mo196"}
        M2GRAU={2017:"mo97",2020:"mo117",2025:"mo137",2030:"mo157",2035:"mo177",2040:"mo197"}
        MSUP  ={2017:"mo98",2020:"mo118",2025:"mo138",2030:"mo158",2035:"mo178",2040:"mo198"}
        MOUT  ={2017:"mo99",2020:"mo119",2025:"mo139",2030:"mo159",2035:"mo179",2040:"mo199"}
        Z132  ="mo331"
        Z504  ="mo332"
        Z434  ="mo333"
        Z422  ="mo334"

        # cluster x zonas        
        clPBDT={
        1:'242;243;244;245;246;247;249;252;253;285;417;418;419;420;421;422;423;424;425;426;427;428;429;430;431;432;433;434;435;436;437;438;439;440;441;442;443;444;445;446;447;448;449;450;451;452;453;454;455;456;457;458;459',
        2:'386;387;388;389;390;391;394;395;398;399;400;401;402;403;404;405;406;407;408;409;410;411;412;413;414;415;416',
        31:'46;47;48;170;171;172;173;177;181;182;186;190;197;198;209;213;214;215;216;217;220;221;222;223;225;228;231;232;234;255;256;265;266;267;397',
        32:'174;175;176;180;183;184;185;187;188;189;192;193;194;195;196;199;200;201;202;203;204;206;207;211;212;218;219;226;230;233;235;257;258;259;260;261;262;263;264',
        4:'110;115;121;122;123;124;125;126;127;133;134;135;136;137;138;139;140;141;142;145;147;148;151;152;153;154;155;156;157;158;159;160;162;163',
        51:'3;4;5;6;7;18;19;20;21;22;25;26;27;28;29;30;31;35;36;41;43;44;45;56;57;58;61;64;65;68;71;74;75;77;78;80;83;84;90;100;107;166;168;169;208;210;238;240;250;251;254;269;274;275;300',
        52:'1;2;8;9;10;11;12;13;14;15;16;17;23;24;32;33;34;37;38;39;40;42;49;52;53;54;55;63;66;67;69;70;72;73;79;82;85;86;87;91;92;93;94;98;99;106;108;128;129;130;131;164;165;167;236;237;239;241;270;302;303;340',
        6:'272;273;276;277;279;280;281;282;283;284;286;287;288;289;290;291;292;293;294;295;304;306;307;308;309;310;311;312;313;314;315;320;323;324;325;326;460;461;462;463;464',
        7:'117;118;119;150;343;344;345;347;348;350;351;355;356;357;358;359;360;361;517',
        8:'111;112;113;316;318;319;321;322;327;328;329;330;331;332;333;334;335;336;337;338;342;476;477;480;481;482;483;484;485;486;487;488;489;490;491;492;493;494;495;496;497;498;499;500;501;502;503;504;505;514',
        9:'50;51;60;62;76;81;89;95;96;97;101;102;103;104;105;268;301;317;341',
        10:'296;297;299;466;467;469;470;471;472;473;474;475;506;507;509;511;512;513',
        11:'161;362;363;364;365;366;367;368;369;370;371;372;373;375;376;378;379;380;382;383;384',
        13:'59;88;109;116;144;205;227;229;278;298;305;377;393;396;465;468;508;515;516'}

        clPBDE={
        1:'242;243;244;245;246;247;249;252;253;285;417;418;419;420;421;422;423;424;425;426;427;428;429;430;431;432;433;434;435;436;437;438;439;440;441;442;443;444;445;446;447;448;449;450;451;452;453;454;455;456;457;458;459',
        10:'296;297;299;466;467;469;470;471;472;473;474;475;506;507;509;511;512;513',
        11:'161;362;363;364;365;366;367;368;369;370;371;372;373;375;376;377;378;379;380;382;383;384',
        13:'36;109;144;227;229;254;295;298;401;468;508;516',
        2:'386;387;388;389;390;391;394;395;398;399;400;402;403;404;405;406;407;408;409;410;411;412;413;414;415;416',
        31:'46;47;48;170;171;172;173;177;181;182;186;190;197;198;209;213;214;215;216;217;220;221;222;223;225;228;231;232;234;255;256;265;266;267;393;396;397',
        32:'174;175;176;180;183;184;185;187;188;189;192;193;194;195;196;199;200;201;202;203;204;205;206;207;211;212;218;219;226;230;233;235;257;258;259;260;261;262;263;264',
        4:'110;115;116;121;122;123;124;125;126;127;133;134;135;136;137;138;139;140;141;142;145;147;148;151;152;153;154;155;156;157;158;159;160;162;163',
        51:'3;4;5;6;7;18;19;20;21;22;25;26;27;28;29;30;31;35;41;43;44;45;56;57;58;59;61;64;65;68;71;74;75;77;78;80;83;84;88;90;100;107;166;168;169;208;210;238;240;250;251;269;274;275;300',
        52:'1;2;8;9;10;11;12;13;14;15;16;17;23;24;32;33;34;37;38;39;40;42;49;52;53;54;55;63;66;67;69;70;72;73;79;82;85;86;87;91;92;93;94;98;99;106;108;128;129;130;131;164;165;167;236;237;239;241;270;302;303;340',
        6:'272;273;276;277;278;279;280;281;282;283;284;286;287;288;289;290;291;292;293;294;304;305;306;307;308;309;310;311;312;313;314;315;320;323;324;325;326;460;461;462;463;464;465',
        7:'117;118;119;150;343;344;345;347;348;350;351;355;356;357;358;359;360;361;517',
        8:'111;112;113;316;318;319;321;322;327;328;329;330;331;332;333;334;335;336;337;338;342;476;477;480;481;482;483;484;485;486;487;488;489;490;491;492;493;494;495;496;497;498;499;500;501;502;503;504;505;514;515',
        9:'50;51;60;62;76;81;89;95;96;97;101;102;103;104;105;268;301;317;341'}

        clPBDO={
        1:'242;243;244;246;247;249;252;417;418;419;420;421;422;423;424;425;426;427;429;430;431;433;434;435;436;437;439;440;441;442;443;444;445;448;449;450;452;453;454;455;458;459',
        10:'296;297;299;466;467;469;470;472;473;474;475;506;507;509;511;512;513',
        11:'161;362;363;364;365;366;367;368;369;370;371;372;375;376;378;379;380;383;384',
        13:'205;211;274;278;298;307;324;373;377;382;387;393;396;407;432;456;468;484;486;508;515',
        2:'386;388;389;391;394;395;398;399;400;401;402;403;404;405;406;408;410;411;412;414;415;416',
        31:'46;47;48;170;171;172;173;177;181;182;186;190;197;198;209;213;214;215;216;217;220;221;222;223;225;227;228;231;232;234;255;256;267;397',
        32:'174;175;176;180;183;184;187;188;189;192;193;194;195;196;199;200;201;202;203;204;206;207;212;218;219;226;229;230;233;235;257;258;259;260;261;262;263;264',
        4:'109;110;115;116;122;123;124;125;126;127;133;134;135;136;137;138;139;140;141;142;144;145;147;148;151;152;153;154;155;156;157;158;159;160;162;163',
        51:'3;5;6;7;18;19;20;21;22;25;26;27;28;30;31;35;36;41;43;45;56;57;58;59;61;64;65;68;71;74;75;77;78;80;83;84;88;90;100;107;166;168;169;208;210;238;240;250;251;254;269;275;300',
        52:'1;2;8;9;10;11;12;13;14;15;16;17;23;24;32;34;37;38;39;40;49;52;53;54;55;63;66;67;69;70;72;73;79;82;85;86;87;91;92;93;94;98;99;106;108;128;129;130;131;164;165;167;236;237;239;241;270;302;303;340',
        6:'272;273;276;277;279;280;281;282;283;284;287;288;289;290;291;292;293;294;295;305;306;309;310;311;312;313;314;315;320;323;325;326;460;461;462;463;464;465',
        7:'117;118;119;150;343;344;345;348;351;355;356;357;358;359;360;361;516;517',
        8:'111;112;113;316;318;319;321;322;327;328;329;330;331;332;333;334;335;336;337;338;342;476;477;480;481;482;485;487;488;489;490;491;492;493;494;495;496;497;498;499;500;501;502;503;505;514',
        9:'50;51;60;62;76;81;89;95;96;97;101;102;103;104;105;268;301;317;341'}

        clPBND={
        1:'243;244;247;253;285;417;418;419;421;422;423;424;425;427;428;430;431;432;434;435;436;438;440;442;445;446;448;449;450;451;454;455;456;458',
        10:'298;466;468;472;506;507;508;511;512',
        11:'161;362;363;366;367;368;369;370;371;372;373;375;376;377;379',
        2:'389;395;398;401;404;405;406;407;408;410;412;414;416',
        31:'46;47;48;171;172;173;177;181;182;190;198;209;214;215;216;217;220;221;223;225;227;228;232;255;256;265;266;267;393;396;397',
        32:'176;180;183;184;189;193;195;200;205;206;207;211;212;218;219;226;229;230;233;235;257;258;259;260;263;264',
        4:'109;110;115;116;121;122;123;124;126;127;133;134;135;136;137;138;139;141;144;145;151;152;153;154;157;159;160;162;163',
        51:'3;5;7;18;19;21;22;25;26;27;28;29;30;31;35;36;41;43;44;45;56;57;58;59;61;64;65;68;71;74;75;77;78;80;83;84;88;90;100;107;166;168;169;208;210;238;240;251;254;269;274;275;300',
        52:'2;8;9;10;11;12;13;15;16;17;23;24;32;34;38;39;42;49;52;53;54;55;63;66;69;70;72;73;79;82;85;86;87;91;93;94;98;99;106;108;165;167;237;239;270;302;303;340',
        6:'272;273;276;277;278;280;281;282;284;286;287;288;289;290;291;295;305;306;311;312;313;314;315;320;323;325;326;460;461;463;464;465',
        7:'117;150;347;350;351;355;358;516',
        8:'111;112;113;316;318;319;321;322;327;328;329;330;331;332;334;335;336;342;476;477;480;481;482;484;485;486;487;489;490;491;492;493;495;496;497;498;499;500;501;502;503;504;505;514;515',
        9:'51;60;62;76;81;89;95;96;97;101;102;103;104;105;301;317;341'}

        clABDT={
        1:'242;243;244;245;246;247;248;249;252;253;285;417;418;419;420;421;423;424;425;426;427;428;429;430;431;432;433;434;435;436;437;438;440;441;442;443;444;445;446;447;448;450;451;452;453;454;455;456;457;458;459',
        10:'296;297;298;299;466;467;468;469;470;471;472;473;474;475;506;507;508;509;511;512',
        11:'161;362;363;364;365;366;367;368;369;370;371;372;373;374;375;376;377;378;379;380;382;383;384',
        13:'1;2;5;68;73;81;82;300;401;404;422;449;478;516',
        2:'386;387;388;389;390;391;392;395;398;399;400;402;403;405;406;407;408;409;410;411;412;413;414;415;416',
        31:'46;47;48;170;171;172;173;177;181;182;186;190;197;198;209;213;214;215;216;217;220;221;222;223;225;227;228;231;232;234;255;256;265;266;267;393;396;397',
        32:'174;175;176;178;180;183;184;185;187;188;189;191;192;193;194;195;196;199;200;201;202;203;204;205;206;207;211;212;218;219;224;226;229;230;233;235;257;258;259;260;261;262;263;264',
        4:'109;110;115;116;121;122;123;124;125;126;127;132;133;134;135;136;137;138;139;140;141;142;144;145;147;148;151;152;153;154;155;156;157;158;159;160;162;163',
        51:'3;4;6;7;18;19;20;21;22;25;26;27;28;29;30;31;35;36;41;43;44;45;56;57;58;59;61;64;65;71;74;75;77;78;80;83;84;88;90;100;107;166;168;169;208;210;238;240;250;251;254;269;274;275',
        52:'8;9;10;11;12;13;14;15;16;17;23;24;32;33;34;37;38;39;40;42;49;52;53;54;55;63;66;67;69;70;72;79;85;86;87;91;92;93;94;98;99;106;108;128;129;130;131;164;165;167;236;237;239;241;270;271;302;303;340',
        6:'272;273;276;277;278;279;280;281;282;283;284;286;287;288;289;290;291;292;293;294;295;304;305;306;307;308;310;311;312;313;314;315;320;323;324;325;326;460;461;462;463;464;465',
        7:'117;118;119;149;150;343;344;345;346;347;348;349;350;351;352;353;354;355;356;358;359;360;361;517',
        8:'111;112;113;316;318;319;321;322;327;328;329;330;331;332;333;334;335;336;337;338;339;342;476;477;479;480;481;482;483;484;485;486;487;488;489;490;491;492;493;494;495;496;497;498;499;500;501;502;503;504;505;514;515',
        9:'50;51;60;62;76;89;95;96;97;101;102;103;104;105;268;301;317;341'}

        clABDE={
        1:'242;243;244;245;246;247;249;252;253;285;417;418;419;420;421;423;424;425;426;427;428;429;430;431;432;433;434;435;437;438;440;441;442;443;444;446;447;448;450;451;452;453;454;455;456;457;458;459',
        10:'296;297;299;466;467;469;470;471;472;473;474;475;506;507;509;511;512',
        11:'161;362;363;364;366;367;368;369;370;372;373;375;376;377;378;379;380;382;383;384',
        13:'24;31;93;109;116;141;229;298;303;314;339;371;395;401;404;422;436;445;449;468;476;508;516',
        2:'386;387;388;389;390;391;394;398;399;400;402;403;405;406;407;408;409;410;411;412;413;414;415;416',
        31:'46;47;48;170;171;172;173;181;182;186;190;197;198;209;213;214;215;216;217;220;221;222;223;225;227;228;231;232;234;255;256;265;266;267;393;396;397',
        32:'174;175;176;178;180;183;184;185;187;188;189;191;192;193;194;195;196;199;200;201;202;203;204;205;206;207;211;212;218;219;224;226;230;233;235;257;258;259;260;261;262;263;264',
        4:'110;115;121;122;123;124;125;126;127;132;133;134;135;136;137;138;139;140;142;144;145;147;148;151;152;153;154;155;156;157;158;159;160;162;163',
        51:'3;4;5;6;7;18;19;20;21;22;25;26;27;28;29;30;35;36;41;43;44;45;56;57;58;59;61;64;65;68;71;74;75;77;78;80;83;84;88;90;100;107;166;168;169;208;210;238;240;250;251;254;269;274;275;300',
        52:'1;2;8;9;10;11;12;13;14;16;17;23;32;33;34;37;38;39;40;42;49;52;53;54;55;63;66;67;69;70;72;73;79;82;85;86;87;91;92;94;98;99;108;128;129;130;131;164;165;167;236;239;241;270;302;340',
        6:'272;273;276;277;278;279;280;281;282;283;284;286;287;288;289;290;291;292;293;294;295;304;305;306;307;308;309;310;311;312;313;315;320;323;324;325;326;460;461;462;463;464;465',
        7:'117;118;119;150;343;344;345;347;348;350;351;355;356;358;359;360;361;517',
        8:'111;112;113;316;318;319;321;322;327;328;329;330;331;332;333;334;335;336;337;338;342;477;478;479;480;481;482;484;485;486;487;488;489;490;491;492;493;494;495;496;497;498;499;500;501;502;503;504;505;514;515',
        9:'50;51;60;62;76;81;89;95;96;97;101;102;103;104;105;268;301;317;341'}

        clABDO={
        1:'242;243;244;246;247;248;249;417;418;419;420;421;423;424;425;426;427;428;429;430;431;432;433;436;437;438;440;441;442;444;445;446;447;448;449;451;455;456;458;459',
        10:'296;298;466;468;472;473;475;506;507;512',
        11:'161;363;364;365;366;367;368;369;370;372;373;374;375;376;377;380;382',
        13:'62;79;100;170;229;362;422;476;485;489;508',
        2:'386;387;389;390;391;392;395;398;400;401;402;403;404;405;406;407;408;410;411;412;413;414;416',
        31:'46;47;171;172;181;182;190;198;209;213;214;215;216;217;220;221;222;223;228;231;232;234;255;256;265;266;267;393;396;397',
        32:'180;183;188;189;191;192;193;195;199;201;202;203;204;205;206;207;211;212;218;219;226;233;235;257;258;262;263;264',
        4:'109;115;116;121;123;126;127;132;133;134;135;136;137;138;139;140;141;144;145;148;151;152;153;154;155;156;158;159;160;162;163',
        51:'3;4;5;6;7;18;19;20;21;22;25;26;27;28;29;30;31;35;36;41;43;44;45;56;57;58;59;61;64;65;68;71;74;75;77;78;80;83;84;88;90;107;166;168;169;208;210;238;240;251;254;269;274;275;300',
        52:'1;2;8;9;10;12;13;14;15;16;17;23;24;32;34;39;40;42;49;52;53;54;55;63;66;67;69;70;72;73;82;85;86;87;91;92;93;94;99;106;108;128;129;130;131;164;165;167;236;237;239;241;270;271;302;303;340',
        6:'272;273;276;277;278;279;280;281;282;283;284;286;287;288;289;290;291;293;294;295;304;305;306;309;311;312;313;314;315;323;324;460;461;462;463',
        7:'344;345;347;348;351;356;358;360;516',
        8:'111;113;316;318;319;321;322;327;328;329;330;331;334;335;336;337;338;339;342;477;478;481;486;490;491;492;496;497;498;499;500;501;502;514;515',
        9:'50;51;60;76;81;89;95;96;97;101;102;103;104;105;268;301;317;341'}

        clABND={
        1:'243;245;247;249;253;285;417;418;419;420;421;422;423;426;427;428;429;430;432;433;437;438;440;441;442;445;446;447;448;449;450;451;454;455;456;457;458;459',
        10:'296;298;466;468;471;472;474;506;507;508;511;512',
        11:'161;362;363;365;366;367;369;371;372;373;375;377;378;382;384',
        2:'386;387;391;395;398;399;400;401;404;405;406;407;409;410;412;413;414;416',
        31:'46;47;48;170;171;172;173;181;182;197;198;209;214;215;216;217;221;222;225;227;232;255;256;265;267;393;396;397',
        32:'175;178;180;184;188;193;199;204;206;207;211;218;219;224;226;229;230;235;258;259;260;261;262;264',
        4:'109;110;115;116;121;122;123;124;126;127;133;134;136;137;139;141;142;144;147;148;151;152;153;154;156;157;162;163',
        51:'4;5;6;7;18;19;20;21;22;27;28;29;30;31;35;36;41;43;44;45;56;57;59;61;64;65;68;71;74;75;77;78;80;83;84;88;100;107;166;168;169;208;210;238;240;251;254;269;274;275;300',
        52:'1;2;8;9;12;13;14;16;17;23;24;32;34;37;38;39;42;49;52;53;54;55;63;66;67;69;70;72;73;79;82;85;86;87;92;93;94;99;106;129;131;164;167;237;239;241;270;271;302;303;340',
        6:'272;273;277;278;279;280;282;284;286;287;291;304;305;310;311;312;314;315;323;325;326;461;463;464;465',
        7:'117;150;347;350;351;355;358;516',
        8:'111;112;113;316;318;319;321;322;327;328;329;330;331;334;336;338;342;476;477;480;481;482;485;486;489;490;491;492;493;495;498;499;500;501;503;504;514;515',
        9:'51;60;62;76;81;95;96;97;101;102;103;104;105;268;301;317;341'}

        # equacoes dos clusters
        eqPBDT={
        1:"exp(1.066622*ln(1+"+POP[anoescolhido]+")+0.5061056*ln(1+"+RPC[anoescolhido]+")-5.935046)",
        2:"exp(1.028807*ln(1+"+POP[anoescolhido]+")-2.12994)",
        31:"exp(0.3396091*ln(1+"+POPAB[anoescolhido]+")+0.7043816*ln(1+"+POPCDE[anoescolhido]+")-1.304186)",
        32:"exp(0.5451342*ln(1+"+POPB[anoescolhido]+")+0.6943276*ln(1+"+POPCDE[anoescolhido]+")-3.310634)",
        4:"exp(0.9486875*ln(1+"+POP[anoescolhido]+")+0.4406962*ln(1+"+RPC[anoescolhido]+")-4.183142)",
        51:"exp(1.354749*ln(1+"+POP[anoescolhido]+")+0.1723799*ln(1+"+RPC[anoescolhido]+")-6.337669)",
        52:"exp(1.011192*ln(1+"+POP[anoescolhido]+")-0.2324456*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-1.579562)",
        6:"exp(0.4501822*ln(1+"+POPB[anoescolhido]+")+0.6173392*ln(1+"+POPCDE[anoescolhido]+")+0.5981423*ln(1+"+RPC[anoescolhido]+")-5.568369)",
        7:"exp(1.126547*ln(1+"+POP[anoescolhido]+")+0.8313446*ln(1+"+RPC[anoescolhido]+")-8.72285)",
        8:"exp(0.9602903*ln(1+"+POP[anoescolhido]+")-0.0676638*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-0.9676981)",
        9:"exp(1.002689*ln(1+"+POP[anoescolhido]+")-1.471782)",
        10:"exp(1.107579*ln(1+"+POPCDE[anoescolhido]+")+1.19757*ln(1+"+RFAM[anoescolhido]+")-11.84266)",
        11:"exp(1.140246*ln(1+"+POP[anoescolhido]+")+0.4829041*ln(1+"+RPC[anoescolhido]+")-6.611796)",
        13:"exp(0.2623679*ln(1+"+POPAB[anoescolhido]+")+0.2271952*ln(1+"+POPCDE[anoescolhido]+")+4.929579)"}

        eqABDT={
        1:"exp(0.778094*ln(1+"+EMPT[anoescolhido]+"')+0.31762*ln(1+"+EMPS[anoescolhido]+"')-0.1480631*("+POPCDE[anoescolhido]+"'/"+POPAB[anoescolhido]+"')+2.326274*"+Z434+"'-1.095834)",
        2:"0.475746*"+EMPT[anoescolhido]+"'+122.1932",
        31:"0.470264*"+EMPT[anoescolhido]+"'-241.5487",
        32:"0.470264*"+EMPT[anoescolhido]+"'-241.5487",
        4:"0.2018359*"+EMPT[anoescolhido]+"'+0.9483192*"+EMPS[anoescolhido]+"'+4.725601*"+RPC[anoescolhido]+"'+9026.077*"+Z132+"'-5225.384",
        51:"0.6189266*"+EMP[anoescolhido]+"'-383.0595",
        52:"0.6189266*"+EMP[anoescolhido]+"'-383.0595",
        6:"exp(0.926544*ln(1+"+EMP[anoescolhido]+"')+1.156214*ln(1+"+RPC[anoescolhido]+"')-8.561225)",
        7:"exp(0.901618*ln(1+"+EMP[anoescolhido]+"')-0.2442776*("+POPAB[anoescolhido]+"'/(0.001+"+POPAB[anoescolhido]+"'))*("+POPCDE[anoescolhido]+"'/"+POPAB[anoescolhido]+"')+0.2408442)",
        8:"exp(1.016929*ln(1+"+EMP[anoescolhido]+"')-0.1190019*("+POPAB[anoescolhido]+"'/(0.001+"+POPAB[anoescolhido]+"'))*("+POPCDE[anoescolhido]+"'/"+POPAB[anoescolhido]+"')-0.9088342)",
        9:"0.6897747*"+EMP[anoescolhido]+"'-968.044",
        10:"exp(1.185074*ln(1+"+EMP[anoescolhido]+"')-2.877783)",
        11:"(0.5883158*"+EMPT[anoescolhido]+"'-287.6567)",
        13:"0.8071598*"+EMPT[anoescolhido]+"'-5238.632"}

        eqPBDE={
        1:"exp(1.00258*ln(1+"+POP[anoescolhido]+")+0.6979664*ln(1+"+RPC[anoescolhido]+")-7.349225)",
        2:"exp(0.7644748*ln(1+"+POPB[anoescolhido]+")+0.8579239)",
        31:"exp(1.067198*ln(1+"+POPAB[anoescolhido]+")+0.1069335*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-2.325332)",
        32:"exp(0.9993575*ln(1+"+POPCDE[anoescolhido]+")-0.2989647*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-1.433642)",
        4:"0.3845792*"+POPA[anoescolhido]+"+0.1188282*"+POPB[anoescolhido]+"+0.1026589*"+POPC[anoescolhido]+"-86.14226",
        51:"0.1304818*"+POPA[anoescolhido]+"+0.1085687*"+POPB[anoescolhido]+"+819.4389 ",
        52:"exp(0.7300278*ln(1+"+POPCDE[anoescolhido]+")+2.323102*ln(1+"+RFAM[anoescolhido]+")-18.73506)",
        6:"0.4911269*"+POPA[anoescolhido]+"+0.126599*"+POPB[anoescolhido]+"+0.0679348*"+POPC[anoescolhido]+"-97.80875 ",
        7:"exp(0.8584407*ln(1+"+POP[anoescolhido]+")-0.2077525*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-0.5689418)",
        8:"exp(1.120662*ln(1+"+POP[anoescolhido]+")+0.8747886*ln(1+"+RPC[anoescolhido]+")-9.939717 )",
        9:"exp(0.8268143*ln(1+"+POP[anoescolhido]+")-0.1977768)",
        10:"0.1786075*"+POPAB[anoescolhido]+"+0.0675902*"+POPCDE[anoescolhido]+"+417.3224 ",
        11:"exp(1.26944*ln(1+"+POPAB[anoescolhido]+")+0.2629093*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-4.770589 )",
        13:"exp(0.606919*ln(1+"+POP[anoescolhido]+")-0.1423655*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")+2.815623)"}

        eqABDE={
        1:"exp(0.0794664*ln(1+"+MSUP[anoescolhido]+"')+0.2281577*ln(1+"+MCRE[anoescolhido]+"')+0.3645052*ln(1+"+M2GRAU[anoescolhido]+"')+3.408583)",
        2:"exp(0.15971*ln(1+"+MOUT[anoescolhido]+"')+0.6205582*ln(1+"+M1GRAU[anoescolhido]+"')+2.082597)",
        31:"exp(0.4086183*ln(1+"+MPUB[anoescolhido]+"')+0.1326484*ln(1+"+MPAR[anoescolhido]+"')+3.712038)",
        32:"0.2049196*"+MAT[anoescolhido]+"'+700.7759",
        4:"exp(0.170418*ln(1+"+M1GRAU[anoescolhido]+"')+0.2903098*ln(1+"+M2GRAU[anoescolhido]+"')+0.0867949*ln(1+"+MOUT[anoescolhido]+"')+4.666944)",
        51:"exp(1.012189*ln(1+"+MAT[anoescolhido]+"')-0.8663311)",
        52:"exp(0.1647274*ln(1+"+MSUP[anoescolhido]+"')+0.1503171*ln(1+"+M1GRAU[anoescolhido]+"')+0.2092234*ln(1+"+MCRE[anoescolhido]+"')+0.122034*ln(1+"+MOUT[anoescolhido]+"')+3.872933)",
        6:"0.2185614*"+MAT[anoescolhido]+"'-421.7925*("+POPAB[anoescolhido]+"'/(0.001+"+POPAB[anoescolhido]+"'))*("+POPCDE[anoescolhido]+"'/"+POPAB[anoescolhido]+"')+2752.495",
        7:"exp(0.8840723*ln(1+"+MAT[anoescolhido]+"')-0.3973773)",
        8:"exp(0.9704046*ln(1+"+MAT[anoescolhido]+"')-0.271594*("+POPCDE[anoescolhido]+"'/(1+"+POPAB[anoescolhido]+"'))-0.486209-3.231249*"+Z504+"')",
        9:"exp(0.1922314*ln(1+"+MCRE[anoescolhido]+"')+0.2004687*ln(1+"+M1GRAU[anoescolhido]+"')+0.1284136*ln(1+"+M2GRAU[anoescolhido]+"')+4.193366)",
        10:"exp(0.8108552*ln(1+"+M1GRAU[anoescolhido]+"')+0.3966261*ln(1+"+M2GRAU[anoescolhido]+"')+0.0375732*("+POPAB[anoescolhido]+"'/(0.001+"+POPAB[anoescolhido]+"'))*("+POPCDE[anoescolhido]+"'/"+POPAB[anoescolhido]+"')-1.72501)",
        11:"exp(1.69277*ln(1+"+M1GRAU[anoescolhido]+"')+1.40312*ln(1+"+RPC[anoescolhido]+"')-16.54978)",
        13:"0.1261477*"+MAT[anoescolhido]+"'+1.969617*"+RPC[anoescolhido]+"'+25726.03*"+Z422+"'+7974.135"}

        eqPBDO={
        1:"0.0219736*"+POP[anoescolhido]+"+500.6403",
        2:"0.286148*"+POPA[anoescolhido]+"+0.0444017*"+POPB[anoescolhido]+"+246.9354*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-341.0408",
        31:"exp(1.112218*ln(1+"+POPAB[anoescolhido]+")+0.2025446*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-4.279083)",
        32:"0.0395817*"+POPC[anoescolhido]+"-317.6258*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")+726.8279",
        4:"exp(0.9480517*ln(1+"+POP[anoescolhido]+")-3.095041)",
        51:"exp(0.2433418*ln(1+"+POPAB[anoescolhido]+")+0.520258*ln(1+"+POPCDE[anoescolhido]+")+0.9253429*ln(1+"+RPC[anoescolhido]+")-7.619475)",
        52:"exp(0.2433418*ln(1+"+POPAB[anoescolhido]+")+0.520258*ln(1+"+POPCDE[anoescolhido]+")+0.9253429*ln(1+"+RPC[anoescolhido]+")-7.619475)",
        6:"0.0286621*"+POP[anoescolhido]+"-305.1906*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")+482.5519",
        7:"exp(0.944657*ln(1+"+POP[anoescolhido]+")-3.354407)",
        8:"exp(0.975131*ln(1+"+POPC[anoescolhido]+")-0.4459895*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-2.11119)",
        9:"0.042495*"+POP[anoescolhido]+"-36.72978",
        10:"exp(1.150115*ln(1+"+POP[anoescolhido]+")-5.272539)",
        11:"exp(0.8578229*ln(1+"+POPC[anoescolhido]+")+1.742832*ln(1+"+RPC[anoescolhido]+")-13.93547)",
        13:"exp(0.4455678*ln(1+"+POP[anoescolhido]+")+3.505734)"}

        eqABDO={
        1:"exp(0.7905926*ln(1+"+EMPT[anoescolhido]+"')-1.031451)",
        2:"0.0372197*"+EMP[anoescolhido]+"'+570.0854",
        31:"exp(1.088088*ln(1+"+EMPT[anoescolhido]+"')-3.502826)",
        32:"0.936795*"+MOUT[anoescolhido]+"'-0.1918243*"+MCRE[anoescolhido]+"'+0.3308173*"+M2GRAU[anoescolhido]+"'+566.447",
        4:"exp(1.31511*ln(1+"+EMP[anoescolhido]+"')-6.470912)",
        51:"exp(1.000311*ln(1+"+EMP[anoescolhido]+"')+0.2053613*ln(1+"+MOUT[anoescolhido]+"')-4.139744)",
        52:"exp(0.1319912*ln(1+"+MPUB[anoescolhido]+"')+0.4997936*ln(1+"+EMPT[anoescolhido]+"')+1.251597)",
        6:"0.0774085*"+M1GRAU[anoescolhido]+"'+590.9862",
        7:"exp(1.31511*ln(1+"+EMP[anoescolhido]+"')-6.470912)",
        8:"0.2106433*"+MCRE[anoescolhido]+"'+0.0320832*"+EMP[anoescolhido]+"'+86.39126",
        9:"0.2106433*"+MCRE[anoescolhido]+"'+0.0320832*"+EMP[anoescolhido]+"'+86.39126",
        10:"0.0774085*"+M1GRAU[anoescolhido]+"'+590.9862",
        11:"exp(1.088088*ln(1+"+EMPT[anoescolhido]+"')-3.502826)",
        13:"0.1475075*"+EMPT[anoescolhido]+"'+1.214468*"+RPC[anoescolhido]+"'+499.9773"}

        eqPBND={
        1:"exp(0.1484775*ln(1+"+POPA[anoescolhido]+")+2.197188*ln(1+"+RFAM[anoescolhido]+")+0.4162197*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-12.63467)",
        2:"exp(0.9935445*ln(1+"+POPDE[anoescolhido]+")+0.461119*ln(1+"+EMPS[anoescolhido]+")+3.627767*ln(1+"+RPC[anoescolhido]+")-30.56921)",
        31:"exp(0.7934359*ln(1+"+M1GRAU[anoescolhido]+")-0.3612506)",
        32:"0.2283827*"+MCRE[anoescolhido]+"+2.841894*"+RPC[anoescolhido]+"-2401.973",
        4:"0.9945689*"+RPC[anoescolhido]+"-296.4703",
        51:"exp(0.9467787*ln(1+"+EMPT[anoescolhido]+")+0.4564414*ln(1+"+M1GRAU[anoescolhido]+")-6.590959)",
        52:"exp(1.083254*ln(1+"+EMP[anoescolhido]+")-0.2539452*("+POPAB[anoescolhido]+"/(0.001+"+POPAB[anoescolhido]+"))*("+POPCDE[anoescolhido]+"/"+POPAB[anoescolhido]+")-4.540141)",
        6:"exp(0.359543*ln(1+"+MCRE[anoescolhido]+")+3.653729)",
        7:"exp(0.3301701*ln(1+"+M1GRAU[anoescolhido]+")+0.0999036*ln(1+"+MOUT[anoescolhido]+")+3.211388)",
        8:"exp(0.3301701*ln(1+"+M1GRAU[anoescolhido]+")+0.0999036*ln(1+"+MOUT[anoescolhido]+")+3.211388)",
        9:"exp(0.9774828*ln(1+"+POPB[anoescolhido]+")+0.3984128*ln(1+"+POPDE[anoescolhido]+")+0.6400036*ln(1+"+MPAR[anoescolhido]+")-7.567117)",
        10:"exp(0.3301701*ln(1+"+M1GRAU[anoescolhido]+")+0.0999036*ln(1+"+MOUT[anoescolhido]+")+3.211388)",
        11:"exp(1.297991*ln(1+"+MAT[anoescolhido]+")-5.855734)",
        13:"0"}

        eqABND={
        1:"exp(1.140025*ln(1+"+EMPT[anoescolhido]+"')-4.947606)",
        2:"exp(0.2112486*ln(1+"+MPUB[anoescolhido]+"')+1.060154*ln(1+"+RPC[anoescolhido]+"')-2.584079)",
        31:"exp(0.8540849*ln(1+"+EMPS[anoescolhido]+"')+0.1050214*ln(1+"+MSUP[anoescolhido]+"')-0.8979158)",
        32:"exp(0.7656525*ln(1+"+M1GRAU[anoescolhido]+"')-0.515832*("+POPAB[anoescolhido]+"'/(0.001+"+POPAB[anoescolhido]+"'))*("+POPCDE[anoescolhido]+"'/"+POPAB[anoescolhido]+"')+1.109455)",
        4:"exp(1.180944*ln(1+"+RFAM[anoescolhido]+"')-3.473487)",
        51:"0.1797909*"+M1GRAU[anoescolhido]+"'+0.0281457*"+EMP[anoescolhido]+"'-187.4645",
        52:"exp(0.1295166*ln(1+"+MPAR[anoescolhido]+"')+0.9618447*ln(1+"+EMP[anoescolhido]+"')-4.197106)",
        6:"exp(0.6883892*ln(1+"+EMP[anoescolhido]+"')-0.2964317)",
        7:"exp(1.180944*ln(1+"+RFAM[anoescolhido]+"')-3.473487)",
        8:"0.1421054*"+MSUP[anoescolhido]+"'+0.0953418*"+EMPS[anoescolhido]+"'+473.7001",
        9:"exp(0.6883892*ln(1+"+EMP[anoescolhido]+"')-0.2964317)",
        10:"exp(1.180944*ln(1+"+RFAM[anoescolhido]+"')-3.473487)",
        11:"exp(0.2112486*ln(1+"+MPUB[anoescolhido]+"')+1.060154*ln(1+"+RPC[anoescolhido]+"')-2.584079)",
        13:"0"}

        equacoes={
        "PBDT":eqPBDT,"PBDE":eqPBDE,"PBDO":eqPBDO,"PBND":eqPBND,
        "ABDT":eqABDT,"ABDE":eqABDE,"ABDO":eqABDO,"ABND":eqABND}
        
        clusters={
        "PBDT":clPBDT,"PBDE":clPBDE,"PBDO":clPBDO,"PBND":clPBND,
        "ABDT":clABDT,"ABDE":clABDE,"ABDO":clABDO,"ABND":clABND}

        
        # -----------------
        tempo = time.time()
        # ==================
        print "início da execução: ", time.ctime()
        # ------------------

        # ------------------
        print "Parte 1: Criar (ou zerar) as matrizes que receberão os resultados: ",
        # ------------------
        tempotarefa = time.time()

        create_matrix = _m.Modeller().tool("inro.emme.data.matrix.create_matrix")

        for mod in modelos:
            new_mat = create_matrix(matrix_id=matout[mod],
                        matrix_name=mod+str(anoescolhido)+'517z',
                        matrix_description=mod+str(anoescolhido)+'517z',
                        default_value=0,
                        overwrite=True,
                        scenario=scenarioATU) 
            new_mat = create_matrix(matrix_id=matfinal[mod],
                        matrix_name=mod+str(anoescolhido)+'2259z',
                        matrix_description=mod+str(anoescolhido)+'2259z',
                        default_value=0,
                        overwrite=True,
                        scenario=scenarioATU) 

        print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
        # ------------------
        print "Parte 2: Roda modelos de Geracao ",
        # ------------------
        tempotarefa = time.time()

        compute_matrix = _m.Modeller().tool("inro.emme.matrix_calculation.matrix_calculator")
        compute_matrix_spec = {
                "expression": "0",
                "result": "mo120",
                "constraint": {
                    "by_value": None,
                    "by_zone": {
                        "destinations": None,
                        "origins": "123"
                    }
                },
                "aggregation": {
                    "origins": None,
                    "destinations": None
                },
                "type": "MATRIX_CALCULATION"
            }

        # calcula vetores mo e md de cada modelo no ano escolhido
        for mod in modelos:
            clustersnum = [x for x in clusters[mod]]
            for cl in clustersnum:
                compute_matrix_spec["result"]=matout[mod]
                compute_matrix_spec["expression"]="("+equacoes[mod][cl]+")*"+str(fat3p1[mod])+"*"+str(fatPAOD[mod])
                print compute_matrix_spec["expression"]
                print mod,cl
                if mod in modelos_prod:
                    compute_matrix_spec["constraint"]["by_zone"]["origins"]=clusters[mod][cl]
                    compute_matrix_spec["constraint"]["by_zone"]["destinations"]=None
                else:
                    compute_matrix_spec["constraint"]["by_zone"]["origins"]=None
                    compute_matrix_spec["constraint"]["by_zone"]["destinations"]=clusters[mod][cl]
                report = compute_matrix(specification=compute_matrix_spec, scenario=scenarioATU) 

        # elimina valores infinitos dos vetores resultantes (caso existam)
        '''compute_matrix_spec = {
                "expression": "0",
                "result": "mo1",
                "constraint": {
                    "by_value": {
                        "interval_min": 0,
                        "interval_max": 999999999,
                        "condition": "EXCLUDE",
                        "od_values": "mo1"
                    },
                    "by_zone": None
                },
                "aggregation": {
                    "origins": None,
                    "destinations": None
                },
                "type": "MATRIX_CALCULATION"
            }
        for mod in modelos:
            compute_matrix_spec["result"]=matout[mod]
            compute_matrix_spec["constraint"]["by_value"]["od_values"]=matout[mod]
            report = compute_matrix(specification=compute_matrix_spec, scenario=scenarioATU)''' 
                
        print "%0.2f" % ((time.time()-tempotarefa)/60), "min"
        # ------------------
        print "Parte 3: Rezoneamento dos vetores de resultados da Geracao (517 para 2259)",
        # ------------------
        tempotarefa = time.time()

        #matrizes de correspondencia
        mzonant_cab = emmebank.matrix(fatrezon["Zon517"])
        mfatori_cab = emmebank.matrix(fatrezon["PorcOrig"])
        mfatdes_cab = emmebank.matrix(fatrezon["PorcDest"])
        mzonant_dat = mzonant_cab.get_data()
        mfatori_dat = mfatori_cab.get_data()
        mfatdes_dat = mfatdes_cab.get_data()
        
        for mod in modelos:
            mmatout_cab=emmebank.matrix(matout[mod])
            mmatout_dat=mmatout_cab.get_data()
            mmatfim_cab=emmebank.matrix(matfinal[mod])
            mmatfim_dat=mmatfim_cab.get_data()
            for i in mmatfim_dat.indices[0]:
                if mod in modelos_prod:
                    mmatfim_dat.set(i,mmatout_dat.get(mzonant_dat.get(i))*mfatori_dat.get(i))
                else:
                    mmatfim_dat.set(i,mmatout_dat.get(mzonant_dat.get(i))*mfatdes_dat.get(i))
            mmatfim_cab.set_data(mmatfim_dat)
        
        print "Fim da execucao. Tempo total decorrido: ", "%0.2f" % ((time.time()-tempo)/60), "min"
        # ------------------

        #modeller = _m.Modeller()
        #emmebank = modeller.emmebank
        #scenarioATU = modeller.scenario
        
        # -----------
        # Painel de controle
        # -----------
        
        modelos=("BDT","BDE","BDO","BND")

        # vetores de origem e destino que saem do modelo de geracao
        matger = {"BDT":("mo25","md25"),"BDE":("mo26","md26"),"BDO":("mo27","md27"),"BND":("mo28","md28")}

        # betas calibrados, por modelo
        betas = {"BDT":0.0308,"BDE":0.0573,"BDO":0.0444,"BND":0.0474}
        
        # matrizes mf para guardar os resultados
        matfinal = {"BDT":"mf110","BDE":"mf111","BDO":"mf112","BND":"mf113"}
        matfinaltot = "mf114"

        # Matrizes de custos generalizados de TI e de TC, por ano
        matrizes_cgTITC = {2017:("mf201","mf202"),2020:("mf119","mf120"),2025:("mf129","mf130"),2030:("mf131","mf132"),2035:("mf133","mf134"),2040:("mf201","mf202")}

        
        #=====================
        # Matrizes temporarias:
        #=====================
        # Custo Generalizado Total
        mfcgTOT_id = 'mf16'
        # Totais de destino (geracao) balanceado
        mddemGerBal_id = 'md10'
        # Totais de origem (geracao) balanceado
        modemGerBal_id = 'mo10'
        # Matriz de fatores
        mffatores_id = 'mf18'


        for mod in modelos:
            #=====================
            # Matrizes de Insumos:
            #=====================
            # MO: Vetor de Origens do modelo de Geracao 
            modemGer_id=matger[mod][0]
            # MD: Vetor de Destinos do modelo de Geracao 
            mddemGer_id=matger[mod][1]
            # Beta: valor da contante da eq gravitacional
            beta=betas[mod]
            #=====================
            # Matrizes resultantes:
            #=====================
            mfDemMod_id = matfinal[mod]

            #Instancia objetos das matrizes de insumos
            mfcgTI = emmebank.matrix(matrizes_cgTITC[anoescolhido][0])
            mfcgTC = emmebank.matrix(matrizes_cgTITC[anoescolhido][1])
            #mfdemObsTI = emmebank.matrix(mfdemObsTI_id)
            modemGer = emmebank.matrix(modemGer_id)
            mddemGer = emmebank.matrix(mddemGer_id)
            mddemGerBal = emmebank.matrix(mddemGerBal_id)
            modemGerBal = emmebank.matrix(modemGerBal_id)
            #Instancia objetos dos dados das matrizes de insumos
            #mfcgTI_data = mfcgTI.get_data()
            #mfcgTC_data = mfcgTC.get_data()
            #mfdemObsTI_data = mfdemObsTI.get_data()
            modemGer_data = modemGer.get_data()
            mddemGer_data = mddemGer.get_data()

            #Cria a matriz de custo generalizado medio
            create_matrix = _m.Modeller().tool("inro.emme.data.matrix.create_matrix")
            mfcgTOT = create_matrix(matrix_id=mfcgTOT_id, matrix_name="mfcgTOT", matrix_description="CG_Medio", default_value=0, overwrite=True) 

            #Cria a matriz de destinos balanceada
            mddemGerBal = create_matrix(matrix_id=mddemGerBal_id, matrix_name="mdtemp", matrix_description="md temporaria", default_value=0, overwrite=True) 
            
            #Cria a matriz de origens balanceada
            modemGerBal = create_matrix(matrix_id=modemGerBal_id, matrix_name="mdtemp", matrix_description="md temporaria", default_value=0, overwrite=True) 

            print("Calcula a matriz de custo generalizado medio dos transportes individual e coletivo")
            calcula_matrix = _m.Modeller().tool("inro.emme.matrix_calculation.matrix_calculator")
            specification = {"type": "MATRIX_CALCULATION", "result": mfcgTOT_id, "expression": "("+matrizes_cgTITC[anoescolhido][0]+"*1+"+matrizes_cgTITC[anoescolhido][1]+"*1)/2", "constraint": {"by_zone": None, "by_value": None}}
            report = calcula_matrix(specification) 
            mfcgTOT_data = mfcgTOT.get_data()

            #Cria a matriz de fatores
            mffatores = create_matrix(matrix_id=mffatores_id, matrix_name="mffat", matrix_description="Matriz de fatores", default_value=0, overwrite=True)

            #Prepara Fratar
            balance_matrix = _m.Modeller().tool("inro.emme.matrix_calculation.matrix_balancing")
            balance_matrix_spec = {
                    "type": "MATRIX_BALANCING",
                    "od_values_to_balance": "mfxx",
                    "origin_totals": "moxx",
                    "destination_totals": "mdxx",
                    "third_dimension": None,
                    "constraint": {
                        "by_zone": {
                            "origins": "1,999999",
                            "destinations": "1,999999"
                        },
                        "by_value": None
                    },
                    "results": {
                        "od_balanced_values": "mf126",
                        "origin_coefficients": None,
                        "destination_coefficients": None
                    },
                    "max_iterations": 200,
                    "max_relative_error": 0.0001
                }


            # INICIO
            #mfDemMod_data = mfdemObsTI_data

            #-------------
            print("Matriz de Fatores")
            #Calcula a matriz de custo generalizado medio dos transportes individual e coletivo
            specification = {"type": "MATRIX_CALCULATION", "result": mffatores_id, "expression": "exp(-1*"+str(beta)+"*"+mfcgTOT_id+")*(p.ne.q)", "constraint": {"by_zone": None, "by_value": None}}
            report = calcula_matrix(specification) 

            #------------------
            print("Matriz resultante de demanda")
            #Cria a matriz resultante
            mfDemMod = create_matrix(matrix_id=mfDemMod_id, matrix_name="mfDemMod", matrix_description="Matriz de resultados distrib", default_value=0, overwrite=True)
            #Prepara para Fratar
            balance_matrix_spec["od_values_to_balance"] = mffatores_id
            balance_matrix_spec["origin_totals"] = modemGer_id
            balance_matrix_spec["destination_totals"] = mddemGer_id
            balance_matrix_spec["results"]["od_balanced_values"] = mfDemMod_id
            # Corrige totais que nao batem
            matorgtot, matdsttot = 0,0
            for zonanum in modemGer_data.indices[0]:
                matorgtot += modemGer_data.get(zonanum)
            for zonanum in mddemGer_data.indices[0]:
                matdsttot += mddemGer_data.get(zonanum)
            if  abs((matorgtot/matdsttot)-1) > balance_matrix_spec["max_relative_error"]:
                for zonanum in mddemGer_data.indices[0]:
                    resuld = mddemGer_data.get(zonanum)*((matorgtot+matdsttot)/2/matdsttot)
                    mddemGer_data.set(zonanum, resuld)
                for zonanum in modemGer_data.indices[0]:
                    resulo = modemGer_data.get(zonanum)*((matorgtot+matdsttot)/2/matorgtot)
                    modemGer_data.set(zonanum, resulo)
                mddemGerBal.set_data(mddemGer_data)
                balance_matrix_spec["destination_totals"] = mddemGerBal_id
                modemGerBal.set_data(modemGer_data)
                balance_matrix_spec["origin_totals"] = modemGerBal_id
            print("realiza balanceamento")
            report = balance_matrix(specification=balance_matrix_spec, scenario=scenarioATU)
            print("resultados do fratar: relative_difference = " ,report['totals']['relative_difference'], " Relative_errors= ", report['relative_errors'])
            #mfDemMod_data = mfDemMod.get_data()

        #Cria a matriz final total
        mffintot = create_matrix(matrix_id=matfinaltot, matrix_name="mffintot", matrix_description="mf total resultante da distribuicao", default_value=0, overwrite=True) 

        expressao=""
        primeira=True
        for mod in modelos:
            if not primeira:
                expressao+="+"
            else:
                primeira = False
            expressao+=matfinal[mod]

        print("Soma as matrizes de cada modelo na matriz total")
        specification = {"type": "MATRIX_CALCULATION", "result": matfinaltot, "expression": expressao, "constraint": {"by_zone": None, "by_value": None}}
        report = calcula_matrix(specification) 
        
        print "Programa finalizado."

        #modeller = _m.Modeller()
        #emmebank = modeller.emmebank
        #scenarioATU = modeller.scenario
        
        # -----------
        # Painel de controle
        # -----------
        
        modelos=("BDT","BDE","BDO","BND")
        
        # Matrizes de custos generalizados de TI e de TC, por ano
        matrizes_cgTITC = {2017:("mf201","mf202"),2020:("mf119","mf120"),2025:("mf129","mf130"),2030:("mf131","mf132"),2035:("mf133","mf134"),2040:("mf201","mf202")}

        # matrizes mf resultantes do modelo de distribuição
        matfindistr = {"BDT":"mf110","BDE":"mf111","BDO":"mf112","BND":"mf113"}
        
        # matrizes de transformacao final TI
        mo_ocupacao = "mo3"
        mo_motos = "mo4"

        # matrizes variaveis socioeconomicas 2259zonas
        POP   ={2017:"mo340",2020:"mo412",2025:"mo424",2030:"mo436",2035:"mo448",2040:"mo340"}
        POPA  ={2017:"mo341",2020:"mo413",2025:"mo425",2030:"mo437",2035:"mo449",2040:"mo341"}
        POPB  ={2017:"mo342",2020:"mo414",2025:"mo426",2030:"mo438",2035:"mo450",2040:"mo342"}
        POPC  ={2017:"mo343",2020:"mo415",2025:"mo427",2030:"mo439",2035:"mo451",2040:"mo343"}
        POPDE ={2017:"mo344",2020:"mo416",2025:"mo428",2030:"mo440",2035:"mo452",2040:"mo344"}
        RPC   ={2017:"mo345",2020:"mo417",2025:"mo429",2030:"mo441",2035:"mo453",2040:"mo345"}
        EMP   ={2017:"mo346",2020:"mo418",2025:"mo430",2030:"mo442",2035:"mo454",2040:"mo346"}
        EMPS  ={2017:"mo347",2020:"mo419",2025:"mo431",2030:"mo443",2035:"mo455",2040:"mo347"}
        EMPT  ={2017:"mo348",2020:"mo420",2025:"mo432",2030:"mo444",2035:"mo456",2040:"mo348"}
        MAT   ={2017:"mo349",2020:"mo421",2025:"mo433",2030:"mo445",2035:"mo457",2040:"mo349"}
        MSUP  ={2017:"mo55",2020:"mo422",2025:"mo434",2030:"mo446",2035:"mo458",2040:"mo55"}
        TMI   ={2017:"mo31",2020:"mo31",2025:"mo31",2030:"mo31",2035:"mo31",2040:"mo31"}

        # matrizes resultados
        
        mat_proctc = "mf30" # matriz temp para guardar a %TC da divisao modal
        matrizestemp = ["mf115","mf116"]    #mf115 autos - mf116 coletivo
        matrizes_def = {2017:("mf203","mf204"),2020:("mf152","mf153"),2025:("mf162","mf163"),2030:("mf164","mf165"),2035:("mf166","mf167"),2040:("mf168","mf169")}

        # Equacoes de div Modal por modelo (probabilidade de usar o TC)
        eq_dm={
            "BDT":"1/(1+exp(-(-0.0045664*"+matrizes_cgTITC[anoescolhido][1]+"+0.0232339*"+matrizes_cgTITC[anoescolhido][0]+"+0.3664752*("+POPDE[anoescolhido]+"+"+POPC[anoescolhido]+")/"+POP[anoescolhido]+"-3.604907*"+TMI[anoescolhido]+"+.9114817)))",
            "BDE":"1/(1+exp(-(-0.1255437*"+matrizes_cgTITC[anoescolhido][1]+"/"+matrizes_cgTITC[anoescolhido][0]+"+2.203611*"+MSUP[anoescolhido]+"'/"+MAT[anoescolhido]+"'-4.582399*"+TMI[anoescolhido]+"+0.9653881)))",
            "BDO":"1/(1+exp(-(-0.1083817*"+matrizes_cgTITC[anoescolhido][1]+"/"+matrizes_cgTITC[anoescolhido][0]+"+1.191402*"+POPC[anoescolhido]+"/"+POP[anoescolhido]+"-3.076953*"+TMI[anoescolhido]+"+1.128124)))",
            "BND":"1/(1+exp(-(-0.0026805*"+matrizes_cgTITC[anoescolhido][1]+"+0.024183*"+matrizes_cgTITC[anoescolhido][0]+"+2.465168*("+POPB[anoescolhido]+"+"+POPC[anoescolhido]+")/"+POP[anoescolhido]+"-3.559669*"+EMPS[anoescolhido]+"'/"+EMP[anoescolhido]+"'-3.553948)))"}

        '''BDT 1/(1+exp(-(-0.0777147*mf99/mf91-0.2967192*mo35/(mo33+mo34)-5.264221*mo31+1.740971*mo36'+0.0000849*mo37'+.4213036)))
        BDE 1/(1+exp(-(-0.0003713*mf99+0.0361103*mf91+1.144119*mo38'-3.755967*mo31-1.1208)))
        BDO 1/(1+exp(-(-0.0023372*mf99+0.0173274*mf91-0.2020274*mo35/(mo33+mo34)-4.751818*mo31+1.044982)))
        BND 1/(1+exp(-(-0.0011932*mf99+0.019751*mf91+2.631278*mo40-3.998005*mo39'-3.722828)))'''

        # -----------

        #Cria matrizes resultantes temporarias
        create_matrix = _m.Modeller().tool("inro.emme.data.matrix.create_matrix")
        mf = create_matrix(matrix_id=matrizestemp[0], matrix_name="mftifinaltmp", matrix_description="Matriz TI final temporaria ano "+str(anoescolhido), default_value=0, overwrite=True)
        mf = create_matrix(matrix_id=matrizestemp[1], matrix_name="mftcfinaltmp", matrix_description="Matriz TC final temporaria ano "+str(anoescolhido), default_value=0, overwrite=True)

        #Cria matrizes resultantes definitivas
        mf = create_matrix(matrix_id=matrizes_def[anoescolhido][1], matrix_name="mftcfinal"+str(anoescolhido), matrix_description="Matriz TC final ano "+str(anoescolhido), default_value=0, overwrite=True)
        mf = create_matrix(matrix_id=matrizes_def[anoescolhido][0], matrix_name="mftifinal"+str(anoescolhido), matrix_description="Matriz TI final ano "+str(anoescolhido), default_value=0, overwrite=True)
        
        # cria matrizes de probabilidades
        calcula_matrix = _m.Modeller().tool("inro.emme.matrix_calculation.matrix_calculator")
        for mod in modelos:
            print mod
            #calcula %TC da divisao modal
            specification = {"type": "MATRIX_CALCULATION", "result":mat_proctc, "expression": eq_dm[mod], "constraint": {"by_zone": None, "by_value": None}}
            report = calcula_matrix(specification) 

            #calcula div modal - TC
            specification = {"type": "MATRIX_CALCULATION", "result": matrizestemp[1], "expression": mat_proctc+"*"+matfindistr[mod], "constraint": {"by_zone": None, "by_value": None}}
            report = calcula_matrix(specification) 
            
            #calcula div modal - TI
            specification = {"type": "MATRIX_CALCULATION", "result": matrizestemp[0], "expression": "((1-"+mat_proctc+")*"+matfindistr[mod]+")/"+mo_ocupacao+"*"+mo_motos, "constraint": {"by_zone": None, "by_value": None}}
            report = calcula_matrix(specification) 

            # guarda matrizes definitivas
            specification = {"type": "MATRIX_CALCULATION", "result": matrizes_def[anoescolhido][0], "expression":matrizes_def[anoescolhido][0]+"+"+matrizestemp[0] , "constraint": {"by_zone": None, "by_value": None}}
            report = calcula_matrix(specification) 
            specification = {"type": "MATRIX_CALCULATION", "result": matrizes_def[anoescolhido][1], "expression":matrizes_def[anoescolhido][1]+"+"+matrizestemp[1] , "constraint": {"by_zone": None, "by_value": None}}
            report = calcula_matrix(specification) 

        print "Programa finalizado."


        #melhorias no programa:
        # PASSAR AS MATRIZES FINAIS DE UMA ETAPA PRA OUTRA

