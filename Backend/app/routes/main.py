@bp.route('/api/political-data-file', methods=['GET'])
def api_political_data_file():
    """Serve sample_political_data.json as JSON"""
    try:
        json_path = os.path.join(os.path.dirname(__file__), '../../data/sample_political_data.json')
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': f'Could not read JSON file: {str(e)}'}), 500

@bp.route('/api/independence-modeling-file', methods=['GET'])
def api_independence_modeling_file():
    """Serve Markov-based approach text file as plain text"""
    try:
        txt_path = os.path.join(os.path.dirname(__file__), '../../Independence-Driven Data Modeling_ A Markov-Based Approach to Reducing Hidden Dependencies of Data.txt')
        with open(txt_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return content, 200, {'Content-Type': 'text/plain; charset=utf-8'}
    except Exception as e:
        return jsonify({'error': f'Could not read text file: {str(e)}'}), 500
"""
Main routes for the Independence-Driven Data Modeling application
"""

from flask import Blueprint, render_template, request, jsonify, send_file, current_app
import os
import json
import tempfile
import traceback
from werkzeug.utils import secure_filename
from app.models.independence_framework import IndependenceModel, Entity
from app.models.data_processor import DataProcessor, PhilippinePoliticalDataProcessor

bp = Blueprint('main', __name__)

# Global variables to store current analysis
current_model = None
current_processor = None
analysis_results = None

@bp.route('/')
def index():
    """Main landing page"""
    return render_template('index.html')

@bp.route('/upload', methods=['GET', 'POST'])
def upload_data():
    """Handle data upload and processing"""
    global current_model, current_processor, analysis_results
    
    if request.method == 'GET':
        return render_template('upload.html')
    
    try:
        # Handle file upload
        if 'entities_file' not in request.files:
            return jsonify({'error': 'No entities file uploaded'}), 400
        
        entities_file = request.files['entities_file']
        relationships_file = request.files.get('relationships_file')
        
        if entities_file.filename == '':
            return jsonify({'error': 'No entities file selected'}), 400
        
        # Save uploaded files temporarily
        temp_dir = tempfile.mkdtemp()
        entities_path = os.path.join(temp_dir, secure_filename(entities_file.filename))
        entities_file.save(entities_path)
        
        relationships_path = None
        if relationships_file and relationships_file.filename != '':
            relationships_path = os.path.join(temp_dir, secure_filename(relationships_file.filename))
            relationships_file.save(relationships_path)
        
        # Determine processor type
        processor_type = request.form.get('processor_type', 'general')
        
        if processor_type == 'philippine_political':
            current_processor = PhilippinePoliticalDataProcessor()
        else:
            current_processor = DataProcessor()
        
        # Load data based on file type
        file_extension = entities_path.lower().split('.')[-1]
        
        if file_extension == 'json':
            success = current_processor.load_json_data(entities_path)
        elif file_extension == 'csv':
            success = current_processor.load_csv_data(entities_path, relationships_path)
        else:
            return jsonify({'error': 'Unsupported file format. Please use CSV or JSON.'}), 400
        
        if not success:
            return jsonify({'error': 'Failed to load data. Please check file format and content.'}), 400
        
        # Build independence model
        auto_detect = request.form.get('auto_detect_dependencies', 'true').lower() == 'true'
        current_model = current_processor.build_independence_model(auto_detect_dependencies=auto_detect)
        
        # Clean up temporary files
        os.unlink(entities_path)
        if relationships_path:
            os.unlink(relationships_path)
        os.rmdir(temp_dir)
        
        # Get basic statistics
        stats = {
            'entities_count': len(current_processor.entities_data),
            'relationships_count': len(current_processor.relationships_data),
            'entity_sample': list(current_processor.entities_data.keys())[:5]
        }
        
        return jsonify({
            'message': 'Data loaded successfully',
            'statistics': stats,
            'redirect': '/analyze'
        })
    
    except Exception as e:
        print(f"Upload error: {traceback.format_exc()}")
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

@bp.route('/analyze', methods=['GET', 'POST'])
def analyze():
    """Perform independence analysis"""
    global current_model, analysis_results
    
    if not current_model:
        return jsonify({'error': 'No data loaded. Please upload data first.'}), 400
    
    if request.method == 'GET':
        return render_template('analyze.html')
    
    try:
        # Get analysis parameters
        params = request.get_json() or {}
        alpha = float(params.get('alpha', 0.85))
        max_iterations = int(params.get('max_iterations', 100))
        tolerance = float(params.get('tolerance', 1e-6))
        analysis_attribute = params.get('attribute', 'influence_score')
        
        # Update model parameters
        current_model.alpha = alpha
        current_model.max_iterations = max_iterations
        current_model.tolerance = tolerance
        
        # Run analysis
        independence_scores = current_model.compute_independence_scores()
        influential_nodes = current_model.detect_influential_nodes()
        
        # Analyze bias reduction for specified attribute
        bias_analysis = None
        if analysis_attribute in current_model.entities:
            # Check if any entity has this attribute
            has_attribute = any(
                analysis_attribute in entity.attributes 
                for entity in current_model.entities.values()
            )
            
            if has_attribute:
                bias_analysis = current_model.analyze_bias_reduction(analysis_attribute)
        
        # Prepare network data for visualization
        network_data = current_model.export_network_data()
        
        # Special analysis for Philippine political data
        additional_analysis = {}
        if isinstance(current_processor, PhilippinePoliticalDataProcessor):
            dynasties = current_processor.detect_political_dynasties()
            corruption_scores = current_processor.analyze_corruption_indicators()
            
            additional_analysis = {
                'political_dynasties': dynasties,
                'corruption_risk_scores': corruption_scores,
                'dynasty_count': len(dynasties),
                'high_corruption_risk': [
                    entity_id for entity_id, score in corruption_scores.items() 
                    if score > 0.7
                ]
            }
        
        analysis_results = {
            'independence_scores': independence_scores,
            'influential_nodes': influential_nodes,
            'bias_analysis': bias_analysis,
            'network_data': network_data,
            'additional_analysis': additional_analysis,
            'parameters': {
                'alpha': alpha,
                'max_iterations': max_iterations,
                'tolerance': tolerance,
                'analysis_attribute': analysis_attribute
            }
        }
        
        return jsonify({
            'message': 'Analysis completed successfully',
            'results': analysis_results
        })
    
    except Exception as e:
        print(f"Analysis error: {traceback.format_exc()}")
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@bp.route('/results')
def results():
    """Display analysis results"""
    global analysis_results
    
    if not analysis_results:
        return render_template('error.html', 
                             error='No analysis results available. Please run analysis first.')
    
    return render_template('results.html', results=analysis_results)

@bp.route('/api/network_data')
def api_network_data():
    """API endpoint to get network data for visualization"""
    global current_model
    
    if not current_model:
        return jsonify({'error': 'No model loaded'}), 400
    
    try:
        network_data = current_model.export_network_data()
        return jsonify(network_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/api/independence_scores')
def api_independence_scores():
    """API endpoint to get independence scores"""
    global current_model
    
    if not current_model:
        return jsonify({'error': 'No model loaded'}), 400
    
    try:
        if current_model.independence_scores is None:
            current_model.compute_independence_scores()
        
        return jsonify(current_model.independence_scores)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/api/simulate_fair_outcomes', methods=['POST'])
def api_simulate_fair_outcomes():
    """API endpoint to simulate fair outcomes"""
    global current_model
    
    if not current_model:
        return jsonify({'error': 'No model loaded'}), 400
    
    try:
        data = request.get_json() or {}
        attribute = data.get('attribute', 'influence_score')
        remove_influential = data.get('remove_influential', True)
        
        fair_outcomes = current_model.simulate_fair_outcomes(
            attribute=attribute, 
            remove_influential=remove_influential
        )
        
        return jsonify(fair_outcomes)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/export', methods=['POST'])
def export_results():
    """Export analysis results"""
    global analysis_results, current_processor
    
    if not analysis_results:
        return jsonify({'error': 'No results to export'}), 400
    
    try:
        export_format = request.form.get('format', 'json')
        
        if export_format == 'json':
            # Create temporary file
            temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
            json.dump(analysis_results, temp_file, indent=2)
            temp_file.close()
            
            return send_file(
                temp_file.name,
                as_attachment=True,
                download_name='independence_analysis_results.json',
                mimetype='application/json'
            )
        
        else:
            return jsonify({'error': 'Unsupported export format'}), 400
    
    except Exception as e:
        return jsonify({'error': f'Export failed: {str(e)}'}), 500

@bp.route('/sample_data')
def sample_data():
    """Provide sample data for testing"""
    return render_template('sample_data.html')

@bp.route('/api/create_sample', methods=['POST'])
def api_create_sample():
    """Create sample data for demonstration"""
    try:
        data_type = request.form.get('type', 'political')
        
        if data_type == 'political':
            # Create sample Philippine political data
            sample_data = create_sample_political_data()
        else:
            # Create general organizational data
            sample_data = create_sample_organizational_data()
        
        # Save to temporary file
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
        json.dump(sample_data, temp_file, indent=2)
        temp_file.close()
        
        return send_file(
            temp_file.name,
            as_attachment=True,
            download_name=f'sample_{data_type}_data.json',
            mimetype='application/json'
        )
    
    except Exception as e:
        return jsonify({'error': f'Sample creation failed: {str(e)}'}), 500


def create_sample_political_data():
    """Create sample Philippine political network data"""
    entities = [
        {
            "id": "1", "name": "Juan Dela Cruz", "surname": "Dela Cruz",
            "position": "Mayor", "years_in_office": 12, "family_name": "Dela Cruz",
            "institution": "City Hall", "influence_score": 85,
            "unexplained_wealth": 50, "business_interests": 8
        },
        {
            "id": "2", "name": "Maria Dela Cruz", "surname": "Dela Cruz", 
            "position": "Councilor", "years_in_office": 6, "family_name": "Dela Cruz",
            "institution": "City Hall", "influence_score": 65,
            "unexplained_wealth": 30, "business_interests": 4
        },
        {
            "id": "3", "name": "Pedro Santos", "surname": "Santos",
            "position": "Governor", "years_in_office": 8, "family_name": "Santos",
            "institution": "Provincial Capitol", "influence_score": 92,
            "unexplained_wealth": 75, "business_interests": 12
        },
        {
            "id": "4", "name": "Ana Santos", "surname": "Santos",
            "position": "Vice Governor", "years_in_office": 4, "family_name": "Santos",
            "institution": "Provincial Capitol", "influence_score": 70,
            "unexplained_wealth": 45, "business_interests": 6
        },
        {
            "id": "5", "name": "Jose Rodriguez", "surname": "Rodriguez",
            "position": "Congressman", "years_in_office": 15, "family_name": "Rodriguez",
            "institution": "House of Representatives", "influence_score": 88,
            "unexplained_wealth": 65, "business_interests": 10
        }
    ]
    
    relationships = [
        {"source": "1", "target": "2", "weight": 0.9, "type": "family"},
        {"source": "3", "target": "4", "weight": 0.85, "type": "family"},
        {"source": "1", "target": "3", "weight": 0.6, "type": "political_alliance"},
        {"source": "3", "target": "5", "weight": 0.7, "type": "political_alliance"},
        {"source": "1", "target": "5", "weight": 0.5, "type": "institutional"}
    ]
    
    return {"entities": entities, "relationships": relationships}


def create_sample_organizational_data():
    """Create sample organizational hierarchy data"""
    entities = [
        {
            "id": "1", "name": "Alice Johnson", "position": "CEO",
            "department": "Executive", "years_in_position": 10,
            "performance_score": 95, "network_connections": 50
        },
        {
            "id": "2", "name": "Bob Smith", "position": "CTO",
            "department": "Technology", "years_in_position": 7,
            "performance_score": 88, "network_connections": 35
        },
        {
            "id": "3", "name": "Carol Davis", "position": "VP Marketing",
            "department": "Marketing", "years_in_position": 5,
            "performance_score": 82, "network_connections": 40
        },
        {
            "id": "4", "name": "David Wilson", "position": "Senior Developer",
            "department": "Technology", "years_in_position": 3,
            "performance_score": 90, "network_connections": 15
        },
        {
            "id": "5", "name": "Eve Brown", "position": "Marketing Manager",
            "department": "Marketing", "years_in_position": 4,
            "performance_score": 85, "network_connections": 25
        }
    ]
    
    relationships = [
        {"source": "1", "target": "2", "weight": 0.8, "type": "hierarchical"},
        {"source": "1", "target": "3", "weight": 0.8, "type": "hierarchical"},
        {"source": "2", "target": "4", "weight": 0.7, "type": "hierarchical"},
        {"source": "3", "target": "5", "weight": 0.7, "type": "hierarchical"},
        {"source": "2", "target": "3", "weight": 0.4, "type": "collaborative"}
    ]
    
    return {"entities": entities, "relationships": relationships}