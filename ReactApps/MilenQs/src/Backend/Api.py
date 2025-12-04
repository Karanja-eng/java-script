from flask import Flask, request, jsonify
from flask_cors import CORS
from calculations.column import design_column
from calculations.beam import design_beam 
from calculations.slab import design_slab
from calculations.wall import design_wall
from calculations.foundation import design_foundation
from calculations.stairs import design_stairs
from calculations.oneway import design_one_way_slab
from calculations.Twoway import design_two_way_slab

app = Flask(__name__)
CORS(app)



#send data
@app.route('/api/design-column', methods=['POST'])
def design_column_api():

    data = request.json
    Load = data.get('Load')
    Fcu = data.get('Fcu')
    Fy = data.get('Fy')
    AreaP = data.get('AreaP')
    
    if None in [Load, Fcu, Fy, AreaP] or not all(isinstance(i, (int, float)) for i in [Load, Fcu, Fy, AreaP]):
        return jsonify({'success': False, 'message': "invalid input data"}), 400
    result = design_column(Load, Fcu, Fy, AreaP)
    
    return jsonify({"success": True, "data":result})

@app.route('/api/design-beam', methods=['POST'])
def design_column_api():

    data = request.json
    Load = data.get('Load')
    Fcu = data.get('Fcu')
    Fy = data.get('Fy')
    AreaP = data.get('AreaP')
    
    if None in [Load, Fcu, Fy, AreaP] or not all(isinstance(i, (int, float)) for i in [Load, Fcu, Fy, AreaP]):
        return jsonify({'success': False, 'message': "invalid input data"}), 400
    result = design_beam(Load, Fcu, Fy, AreaP)
    
    return jsonify({"success": True, "data":result})

@app.route('/api/design-slab', methods=['POST'])
def design_slab_api():

    data = request.json
    fcu = data.get('Fcu')
    fy = data.get('Fy')
    Qk  = data.get('Qk')
    mod_fctr = data.get('Modification_f')
    secondary = data.get('Riser')
    cover = data.get('Secondary')
    E_span = data.get('E_Span')
    main = data.get('Main')
    
    if None in [fcu, fy, Qk, mod_fctr, secondary, cover, E_span, main] or not all(isinstance(i, (int, float)) for i in [fcu, fy, Qk, mod_fctr, secondary, cover, E_span, main]):
        return jsonify({'success': False, 'message': "invalid input data"}), 400
    result = design_slab(fcu, fy, Qk, mod_fctr, secondary, cover, E_span, main)
    
    return jsonify({"success": True, "data":result})
@app.route('/api/design-one-way-slab', methods=['POST'])
def design_one_way_slab_api():

    data = request.json
    span = data.get('span')
    fcu = data.get('Fcu')
    fy = data.get('Fy')
    Qk  = data.get('Qk')
    h = data.get('height')
    secondary = data.get('Secondary')
    cover = data.get('cover')
    main = data.get('Main')
    
    if None in [fcu, fy, Qk, h, secondary, cover, span, main] or not all(isinstance(i, (int, float)) for i in [fcu, fy, Qk, h, secondary, cover, span, main]):
        return jsonify({'success': False, 'message': "invalid input data"}), 400
    result = design_one_way_slab(fcu, fy, Qk, h, secondary, cover,span, main)
    
    return jsonify({"success": True, "data":result})
@app.route('/api/design-two-way-slab', methods=['POST'])
def design_two_way_slab_api():

    data = request.json
    span = data.get('span')
    fcu = data.get('Fcu')
    fy = data.get('Fy')
    Ly = data.get('Ly')
    Lx = data.get('Lx')
    finishes = data.get('finishes')
    imposed  = data.get('imposed')
    Qk  = data.get('Qk')
    h = data.get('height')
    distribution = data.get('distribution')
    cover = data.get('cover')
    main = data.get('Main')
    
    if None in [fcu, fy,Ly, Lx ,Qk, h, distribution, cover, span, main, finishes, imposed] or not all(isinstance(i, (int, float)) for i in [fcu, fy,Ly, Lx,  Qk, h, distribution, cover, span, main, finishes, imposed]):
        return jsonify({'success': False, 'message': "invalid input data"}), 400
    result = design_two_way_slab(fcu, fy,Ly, Lx, Qk, h, distribution, cover,span, main, finishes, imposed)
    
    return jsonify({"success": True, "data":result})
@app.route('/api/design-stairs', methods=['POST'])
def design_stairs_api():

    data = request.json
    fcu = data.get('Fcu')
    fy = data.get('Fy')
    finishes = data.get('Finishes')
    Qk  = data.get('Qk')
    th = data.get('Tread')
    ris = data.get('Riser')
    cvr = data.get('Cover')
    l = data.get('Length')
    bar = data.get('Bars')
    
    if None in [fcu, fy, finishes, Qk, th ,ris,  cvr,l , bar] or not all(isinstance(i, (int, float)) for i in [fcu, fy, finishes, Qk, th ,ris,  cvr,l , bar]):
        return jsonify({'success': False, 'message': "invalid input data"}), 400
    result = design_stairs(fcu, fy, finishes, Qk, th ,ris,  cvr,l , bar )
    
    return jsonify({"success": True, "data":result})
@app.route('/api/design-foundation', methods=['POST'])
def design_foundation_api():

    data = request.json
    fcu = data.get('Fcu')
    fy = data.get('Fy')
    B_capacity = data.get('Bearing_c')
    QK  = data.get('Qk')
    GK = data.get('Gk')
    S_c = data.get('Side_c')
    c = data.get('Cover')
    h = data.get('height')
    b_D = data.get('Bars')
    
    
    if None in [GK,QK, B_capacity, h,  S_c, b_D, c, fcu, fy] or not all(isinstance(i, (int, float)) for i in [GK,QK, B_capacity, h,  S_c, b_D, c, fcu, fy]):
        return jsonify({'success': False, 'message': "invalid input data"}), 400
    result = design_foundation(GK,QK, B_capacity, h,  S_c, b_D, c, fcu, fy)
    
    return jsonify({"success": True, "data":result})
@app.route('/api/design-wall', methods=['POST'])
def design_wall_api():

    data = request.json
    Load = data.get('Load')
    Fcu = data.get('Fcu')
    Fy = data.get('Fy')
    AreaP = data.get('AreaP')
    
    if None in [Load, Fcu, Fy, AreaP] or not all(isinstance(i, (int, float)) for i in [Load, Fcu, Fy, AreaP]):
        return jsonify({'success': False, 'message': "invalid input data"}), 400
    result = design_wall(Load, Fcu, Fy, AreaP)
    
    return jsonify({"success": True, "data":result})
    
if __name__ == '__main__':
    app.run(port=5000, debug=True)
