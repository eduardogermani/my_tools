import json
import copy

jsonfile = '''{
  "resource": "MODELLER",
  "namespace": "inro.emme.traffic_assignment.sola_traffic_assignment",
  "value": {
    "chart_log_interval": 10,
    "specification": {
      "type": "SOLA_TRAFFIC_ASSIGNMENT",
      "classes": [
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 0.247068403431209
          },
          "results": {
            "link_volumes": "@c1",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 0.533114348848811
          },
          "results": {
            "link_volumes": "@c2",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 0.935308561197711
          },
          "results": {
            "link_volumes": "@c3",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 1.02392968545329
          },
          "results": {
            "link_volumes": "@c4",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 1.09529378140142
          },
          "results": {
            "link_volumes": "@c5",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 1.51949831298257
          },
          "results": {
            "link_volumes": "@c6",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 2.82553185651153
          },
          "results": {
            "link_volumes": "@c7",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 2.93137428158054
          },
          "results": {
            "link_volumes": "@c8",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 6.55081424194297
          },
          "results": {
            "link_volumes": "@c9",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "f",
          "demand": "mf140",
          "generalized_cost": {
            "link_costs": "@custo1",
            "perception_factor": 9.037678999353
          },
          "results": {
            "link_volumes": "@c10",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 0.427556563096518
          },
          "results": {
            "link_volumes": "@c11",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 0.729919560412992
          },
          "results": {
            "link_volumes": "@c12",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 0.734619593387457
          },
          "results": {
            "link_volumes": "@c13",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 0.95036322282883
          },
          "results": {
            "link_volumes": "@c14",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 1.06145091236041
          },
          "results": {
            "link_volumes": "@c15",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 1.30933718193172
          },
          "results": {
            "link_volumes": "@c16",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 1.56307690886057
          },
          "results": {
            "link_volumes": "@c17",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 1.76742867678388
          },
          "results": {
            "link_volumes": "@c18",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 4.73229208246016
          },
          "results": {
            "link_volumes": "@c19",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "b",
          "demand": "mf141",
          "generalized_cost": {
            "link_costs": "@custo2",
            "perception_factor": 8.137166912439
          },
          "results": {
            "link_volumes": "@c20",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 0.388202888029458
          },
          "results": {
            "link_volumes": "@c21",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 0.590934512902854
          },
          "results": {
            "link_volumes": "@c22",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 0.645052518142571
          },
          "results": {
            "link_volumes": "@c23",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 1.08383408990759
          },
          "results": {
            "link_volumes": "@c24",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 1.1386858036133
          },
          "results": {
            "link_volumes": "@c25",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 1.21382755868471
          },
          "results": {
            "link_volumes": "@c26",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 1.82086194859299
          },
          "results": {
            "link_volumes": "@c27",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 2.03459479983258
          },
          "results": {
            "link_volumes": "@c28",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 2.30519306901132
          },
          "results": {
            "link_volumes": "@c29",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "m",
          "demand": "mf142",
          "generalized_cost": {
            "link_costs": "@custo3",
            "perception_factor": 3.11267921373861
          },
          "results": {
            "link_volumes": "@c30",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 0.613231931930595
          },
          "results": {
            "link_volumes": "@c31",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 0.838054258708969
          },
          "results": {
            "link_volumes": "@c32",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 0.94814531585335
          },
          "results": {
            "link_volumes": "@c33",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 1.11484763736315
          },
          "results": {
            "link_volumes": "@c34",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 1.15726667266447
          },
          "results": {
            "link_volumes": "@c35",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 1.20701731470303
          },
          "results": {
            "link_volumes": "@c36",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 1.51427710420601
          },
          "results": {
            "link_volumes": "@c37",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 1.83585240634733
          },
          "results": {
            "link_volumes": "@c38",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 2.16927681976517
          },
          "results": {
            "link_volumes": "@c39",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "a",
          "demand": "mf143",
          "generalized_cost": {
            "link_costs": "@custo4",
            "perception_factor": 2.66617199273539
          },
          "results": {
            "link_volumes": "@c40",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 0.160537383387148
          },
          "results": {
            "link_volumes": "@c41",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 0.261870986425157
          },
          "results": {
            "link_volumes": "@c42",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 0.321691794431483
          },
          "results": {
            "link_volumes": "@c43",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 0.627448637641283
          },
          "results": {
            "link_volumes": "@c44",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 1.51814391266349
          },
          "results": {
            "link_volumes": "@c45",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 1.53004192169524
          },
          "results": {
            "link_volumes": "@c46",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 1.64914954411821
          },
          "results": {
            "link_volumes": "@c47",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 2.40049355707041
          },
          "results": {
            "link_volumes": "@c48",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 4.01873751541465
          },
          "results": {
            "link_volumes": "@c49",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "p",
          "demand": "mf144",
          "generalized_cost": {
            "link_costs": "@custo5",
            "perception_factor": 9.55574018811816
          },
          "results": {
            "link_volumes": "@c50",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 0.673442508260937
          },
          "results": {
            "link_volumes": "@c51",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 0.773959048361271
          },
          "results": {
            "link_volumes": "@c52",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 1.08715955237594
          },
          "results": {
            "link_volumes": "@c53",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 1.65946421893206
          },
          "results": {
            "link_volumes": "@c54",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 1.99838912447372
          },
          "results": {
            "link_volumes": "@c55",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 2.20345022953265
          },
          "results": {
            "link_volumes": "@c56",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 2.34638764886109
          },
          "results": {
            "link_volumes": "@c57",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 3.36852180819843
          },
          "results": {
            "link_volumes": "@c58",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 3.48515290019892
          },
          "results": {
            "link_volumes": "@c59",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "P",
          "demand": "mf145",
          "generalized_cost": {
            "link_costs": "@custo6",
            "perception_factor": 5.7930987247421
          },
          "results": {
            "link_volumes": "@c60",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.117073800948417
          },
          "results": {
            "link_volumes": "@c61",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.184210281247421
          },
          "results": {
            "link_volumes": "@c62",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.302023521855634
          },
          "results": {
            "link_volumes": "@c63",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.356637504637123
          },
          "results": {
            "link_volumes": "@c64",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.401347855530319
          },
          "results": {
            "link_volumes": "@c65",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.59236453162984
          },
          "results": {
            "link_volumes": "@c66",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.641810158945749
          },
          "results": {
            "link_volumes": "@c67",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.710524048399742
          },
          "results": {
            "link_volumes": "@c68",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.863357570720059
          },
          "results": {
            "link_volumes": "@c69",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "k",
          "demand": "mf146",
          "generalized_cost": {
            "link_costs": "@custo7",
            "perception_factor": 0.907041036072371
          },
          "results": {
            "link_volumes": "@c70",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 0.111472085699498
          },
          "results": {
            "link_volumes": "@c71",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 0.32088199778594
          },
          "results": {
            "link_volumes": "@c72",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 0.754568147156679
          },
          "results": {
            "link_volumes": "@c73",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 0.85430518012682
          },
          "results": {
            "link_volumes": "@c74",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 1.3802542600885
          },
          "results": {
            "link_volumes": "@c75",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 1.44743386430597
          },
          "results": {
            "link_volumes": "@c76",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 1.66295270944878
          },
          "results": {
            "link_volumes": "@c77",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 2.25898817818383
          },
          "results": {
            "link_volumes": "@c78",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 3.32967058364308
          },
          "results": {
            "link_volumes": "@c79",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "K",
          "demand": "mf147",
          "generalized_cost": {
            "link_costs": "@custo8",
            "perception_factor": 4.31818445899371
          },
          "results": {
            "link_volumes": "@c80",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 0.124264372379654
          },
          "results": {
            "link_volumes": "@c81",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 0.159792262199375
          },
          "results": {
            "link_volumes": "@c82",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 0.223263112628631
          },
          "results": {
            "link_volumes": "@c83",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 0.247567570302199
          },
          "results": {
            "link_volumes": "@c84",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 0.401463055181297
          },
          "results": {
            "link_volumes": "@c85",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 0.407720077101429
          },
          "results": {
            "link_volumes": "@c86",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 0.477495367079587
          },
          "results": {
            "link_volumes": "@c87",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 0.514812510748359
          },
          "results": {
            "link_volumes": "@c88",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 1.15150276324257
          },
          "results": {
            "link_volumes": "@c89",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "r",
          "demand": "mf148",
          "generalized_cost": {
            "link_costs": "@custo9",
            "perception_factor": 2.34260925852265
          },
          "results": {
            "link_volumes": "@c90",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.0191603001716767
          },
          "results": {
            "link_volumes": "@c91",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.0977570667872175
          },
          "results": {
            "link_volumes": "@c92",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.1041676871784
          },
          "results": {
            "link_volumes": "@c93",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.108304185800539
          },
          "results": {
            "link_volumes": "@c94",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.18578355138894
          },
          "results": {
            "link_volumes": "@c95",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.428262388281774
          },
          "results": {
            "link_volumes": "@c96",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.813160417812262
          },
          "results": {
            "link_volumes": "@c97",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.888151650832998
          },
          "results": {
            "link_volumes": "@c98",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.902233107133156
          },
          "results": {
            "link_volumes": "@c99",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        },
        {
          "mode": "R",
          "demand": "mf149",
          "generalized_cost": {
            "link_costs": "@custo10",
            "perception_factor": 0.988512752849621
          },
          "results": {
            "link_volumes": "@c100",
            "turn_volumes": null,
            "od_travel_times": {
              "shortest_paths": null
            }
          },
          "path_analyses": []
        }
      ],
      "performance_settings": {
        "number_of_processors": "max",
        "network_acceleration": true,
        "u_turns_allowed": true
      },
      "background_traffic": null,
      "stopping_criteria": {
        "max_iterations": 100,
        "relative_gap": 0.0001,
        "best_relative_gap": 0.01,
        "normalized_gap": 0.005
      }
    }
  }
}'''


jsf_orig=json.loads(jsonfile)

numclassesatu = len(jsf_orig["value"]["specification"]["classes"])

jsf_mod=copy.deepcopy(jsf_orig)
#jsf_mod["classes"]=[]
cnt=1   #comeca do 1 porque no banco a primeira e @c1 e nao @c0
for catorig in range(numclassesatu):
    #classatu = copy.deepcopy(jsf_orig["classes"][catorig])
    #print(classatu)
    #classatu["demand"]='mf'+str(dez_mat_frag*10+catorig)
    #classatu["generalized_cost"]['perception_factor']= vVTnovos[frag]
    #classatu['results']['link_volumes']='@c'+str(cnt)
    #if selectLink:
    npa=[
            {
              "link_component": "@sellk",
              "turn_component": None,
              "operator": "+",
              "selection_threshold": {
                "lower": 0.5,
                "upper": 999
              },
              "path_to_od_composition": {
                "considered_paths": "SELECTED",
                "multiply_path_proportions_by": {
                  "analyzed_demand": True,
                  "path_value": False
                }
              },
              "analyzed_demand": None,
              "results": {
                "selected_link_volumes": "@csl1",
                "selected_turn_volumes": None,
                "od_values": "mf130"
              }
            }
          ]
    
    jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"]=npa


    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["link_component"]="@sellk"
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["turn_component"]=None
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["operator"]="+"
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["selection_threshold"]["lower"]=0.5
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["selection_threshold"]["upper"]=9999
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["path_to_od_composition"]["considered_paths"]="SELECTED"
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["path_to_od_composition"]["multiply_path_proportions_by"]["analyzed_demand"]=True
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["path_to_od_composition"]["multiply_path_proportions_by"]["path_value"]=False
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["analyzed_demand"]=None

    jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["results"]["selected_link_volumes"]='@csl'+str(cnt)
    #jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["results"]["selected_turn_volumes"]=None
    jsf_mod["value"]["specification"]["classes"][catorig]["path_analyses"][0]["results"]["od_values"]="mf"+str(500+cnt)

    #jsf_mod["path_analyses"][0]["results"]["od_values"]='mf'+str(dez_mat_select*10+frag)

    #jsf_mod["classes"].append(dict(classatu))
    cnt+=1

#salva o spec tanto em arquivo como em variavel para usar mais pra frente
specification = json.dumps(jsf_mod)
with open(r"D:\TTC\ProjetosAtivos\GEPR03\Rede_Rodoviario\Specifications\sola_tribut_sl_este.ems", "w") as fileout:
    fileout.write(json.dumps(jsf_mod))
