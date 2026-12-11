# Tira de prueba v2 (boton con acople): 5 botones iguales a los de ABXY (cabeza 8,3, aro 9,6, pivote 5,5) con hueco de 3,5 / 3,6 / 3,7 / 3,8 / 3,9 mm
# para elegir con el pulsador 6x6 real cual agarra el embolo (Ø3,5 estandar) sin partirse. De pie, cara plana contra la cama, sin soportes.
# Se hacen lejos del mando (y = -60) en el mismo documento: cuerpos TIRA_<hueco>. Parametros que no son de planos son [P].
import adsk.core, adsk.fusion
D_CAB, H_CAB, D_ARO, H_ARO, D_VAST = 8.3, 4.5, 9.6, 1.2, 5.5
CH_BORE, INS = 0.4, 3.0
LARGO_VAST = 8.3 - 0 + 0          # pivote bajo el aro: en el mando, de z 18,8 a 8,3 = 10,5; aqui solo se imprime lo necesario
LARGO_VAST = 10.5
BORES = (3.5, 3.6, 3.7, 3.8, 3.9)
PASO, Y0 = 14.0, -60.0
def mm(v): return v / 10.0

def hacer(comp, x, y, bore):
    nombre = "TIRA_%.1f" % bore
    if comp.bRepBodies.itemByName(nombre): return
    n = comp.xZConstructionPlane.geometry.normal.y
    inp = comp.constructionPlanes.createInput(); inp.setByOffset(comp.xZConstructionPlane, adsk.core.ValueInput.createByString("%s mm" % (y / n)))
    sk = comp.sketches.add(comp.constructionPlanes.add(inp)); sk.name = "tira_" + nombre
    z1, z2, z3 = H_CAB, H_CAB + H_ARO, H_CAB + H_ARO + LARGO_VAST      # cabeza, aro, punta del pivote (arriba al imprimir)
    zb = z3 - INS; rb = bore / 2.0
    P = lambda px, pz: sk.modelToSketchSpace(adsk.core.Point3D.create(mm(px), mm(y), mm(pz)))
    pts = [(x, 0), (x + D_CAB / 2, 0), (x + D_CAB / 2, z1), (x + D_ARO / 2, z1), (x + D_ARO / 2, z2), (x + D_VAST / 2, z2), (x + D_VAST / 2, z3),
           (x + rb + CH_BORE, z3), (x + rb, z3 - CH_BORE), (x + rb, zb), (x, zb)]
    for i in range(len(pts)): sk.sketchCurves.sketchLines.addByTwoPoints(P(*pts[i]), P(*pts[(i + 1) % len(pts)]))
    eje = sk.sketchCurves.sketchLines.addByTwoPoints(P(x, 0), P(x, zb)); eje.isConstruction = True
    rv = comp.features.revolveFeatures.createInput(sk.profiles.item(0), eje, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    rv.setAngleExtent(False, adsk.core.ValueInput.createByString("360 deg"))
    b = comp.features.revolveFeatures.add(rv).bodies.item(0); b.name = nombre
    print("%s: alto %.2f (esperado %.2f), hueco Ø%.1f x %.1f, perfiles %d" % (nombre, (b.boundingBox.maxPoint.z - b.boundingBox.minPoint.z) * 10, z3, bore, INS, sk.profiles.count))

def run(_context: str):
    comp = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct).rootComponent
    for i, bo in enumerate(BORES): hacer(comp, i * PASO, Y0, bo)     # las ya hechas se saltan
