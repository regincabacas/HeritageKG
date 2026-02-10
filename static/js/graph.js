/**
 * Heritage Knowledge Graph Visualization
 * Uses D3.js for interactive force-directed graph
 */

let graphData = { nodes: [], edges: [] };
let filteredData = { nodes: [], edges: [] };
let simulation;
let svg, g, link, node, labels;
let selectedNode = null;

const API_BASE_URL = '/api';

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeGraph();
    loadCategories();
    loadCountries();
    setupEventListeners();
});

/**
 * Initialize the D3.js graph visualization
 */
function initializeGraph() {
    const container = document.getElementById('graph');
    const width = container.clientWidth;
    const height = container.clientHeight;

    // Create SVG
    svg = d3.select('#graph')
        .append('svg')
        .attr('width', width)
        .attr('height', height)
        .attr('viewBox', [0, 0, width, height]);

    // Add zoom behavior
    const zoom = d3.zoom()
        .on('zoom', (event) => {
            g.attr('transform', event.transform);
        });
    svg.call(zoom);

    // Create main group
    g = svg.append('g');

    // Create force simulation
    simulation = d3.forceSimulation()
        .force('link', d3.forceLink()
            .id(d => d.id)
            .distance(150)
            .strength(0.1))
        .force('charge', d3.forceManyBody()
            .strength(-300)
            .distanceMax(500))
        .force('center', d3.forceCenter(width / 2, height / 2))
        .force('collide', d3.forceCollide().radius(25));

    // Load graph data
    loadGraphData();

    // Handle window resize
    window.addEventListener('resize', () => resizeGraph(width, height));
}

/**
 * Load graph data from API
 */
function loadGraphData() {
    showLoading(true);
    
    fetch(`${API_BASE_URL}/graph/list/`)
        .then(response => response.json())
        .then(data => {
            graphData = data;
            filteredData = JSON.parse(JSON.stringify(data));
            updateVisualization();
            showLoading(false);
        })
        .catch(error => {
            console.error('Error loading graph data:', error);
            showError('Failed to load graph data');
            showLoading(false);
        });
}

/**
 * Update the graph visualization
 */
function updateVisualization() {
    // Remove existing elements
    g.selectAll('*').remove();

    // Create links
    link = g.append('g')
        .selectAll('line')
        .data(filteredData.edges, d => `${d.source}-${d.target}`)
        .enter()
        .append('line')
        .attr('class', 'link')
        .attr('stroke-width', d => d.strength * 3);

    // Create link labels
    const linkLabels = g.append('g')
        .selectAll('text')
        .data(filteredData.edges, d => `${d.source}-${d.target}`)
        .enter()
        .append('text')
        .attr('class', 'link-label')
        .text(d => d.label);

    // Create nodes
    node = g.append('g')
        .selectAll('circle')
        .data(filteredData.nodes, d => d.id)
        .enter()
        .append('circle')
        .attr('class', d => `node ${d.type}`)
        .attr('r', d => d.size || (d.type === 'site' ? 12 : 8))
        .attr('fill', d => d.color)
        .on('click', (event, d) => selectNode(event, d))
        .on('mouseover', (event, d) => showTooltip(event, d))
        .on('mouseout', hideTooltip)
        .call(drag(simulation));

    // Create node labels
    labels = g.append('g')
        .selectAll('text')
        .data(filteredData.nodes, d => d.id)
        .enter()
        .append('text')
        .attr('class', 'node-label')
        .attr('dy', '.35em')
        .text(d => d.name.substring(0, 3));

    // Update simulation
    simulation.nodes(filteredData.nodes);
    simulation.force('link').links(filteredData.edges);

    // Update positions on tick
    simulation.on('tick', () => {
        link
            .attr('x1', d => findNode(d.source).x)
            .attr('y1', d => findNode(d.source).y)
            .attr('x2', d => findNode(d.target).x)
            .attr('y2', d => findNode(d.target).y);

        linkLabels
            .attr('x', d => (findNode(d.source).x + findNode(d.target).x) / 2)
            .attr('y', d => (findNode(d.source).y + findNode(d.target).y) / 2);

        node
            .attr('cx', d => d.x)
            .attr('cy', d => d.y);

        labels
            .attr('x', d => d.x)
            .attr('y', d => d.y);
    });

    simulation.alpha(1).restart();
}

/**
 * Find node by ID
 */
function findNode(id) {
    return filteredData.nodes.find(n => n.id === id);
}

/**
 * Handle node selection
 */
function selectNode(event, d) {
    event.stopPropagation();
    
    // Remove previous selection
    d3.selectAll('.node').classed('selected', false);
    
    // Select new node
    d3.select(event.target).classed('selected', true);
    selectedNode = d;

    // Show node details
    displayNodeDetails(d);
}

/**
 * Display node details in the sidebar
 */
function displayNodeDetails(node) {
    const infoPanel = document.getElementById('node-info');
    
    let html = `
        <div class="info-item">
            <strong>${node.name}</strong>
            <span style="color: #666; font-size: 0.8rem;">Type: ${node.type}</span>
        </div>
        <div class="info-item">
            <strong>Category:</strong>
            ${node.category}
        </div>
    `;

    if (node.type === 'site') {
        html += `
            <div class="info-item">
                <strong>Coordinates:</strong>
                ${node.y.toFixed(4)}, ${node.x.toFixed(4)}
            </div>
        `;
    }

    infoPanel.innerHTML = html;
}

/**
 * Load categories for filter
 */
function loadCategories() {
    fetch(`${API_BASE_URL}/categories/`)
        .then(response => response.json())
        .then(data => {
            const select = document.getElementById('category-filter');
            data.results?.forEach(cat => {
                const option = document.createElement('option');
                option.value = cat.id;
                option.textContent = cat.name;
                select.appendChild(option);
            }) || data.forEach(cat => {
                const option = document.createElement('option');
                option.value = cat.id;
                option.textContent = cat.name;
                select.appendChild(option);
            });
        })
        .catch(error => console.error('Error loading categories:', error));
}

/**
 * Load countries for filter
 */
function loadCountries() {
    fetch(`${API_BASE_URL}/countries/`)
        .then(response => response.json())
        .then(data => {
            const select = document.getElementById('country-filter');
            data.results?.forEach(country => {
                const option = document.createElement('option');
                option.value = country.id;
                option.textContent = country.name;
                select.appendChild(option);
            }) || data.forEach(country => {
                const option = document.createElement('option');
                option.value = country.id;
                option.textContent = country.name;
                select.appendChild(option);
            });
        })
        .catch(error => console.error('Error loading countries:', error));
}

/**
 * Setup event listeners for filters
 */
function setupEventListeners() {
    document.getElementById('category-filter').addEventListener('change', applyFilters);
    document.getElementById('country-filter').addEventListener('change', applyFilters);
    document.getElementById('search-input').addEventListener('input', applyFilters);
    document.getElementById('reset-filters').addEventListener('click', resetFilters);
    document.getElementById('export-graph').addEventListener('click', exportGraph);
    document.getElementById('graph').addEventListener('click', clearSelection);
}

/**
 * Apply filters to graph data
 */
function applyFilters() {
    const categoryId = document.getElementById('category-filter').value;
    const countryId = document.getElementById('country-filter').value;
    const searchTerm = document.getElementById('search-input').value.toLowerCase();

    let params = new URLSearchParams();
    if (categoryId) params.append('category', categoryId);
    if (countryId) params.append('country', countryId);

    const url = categoryId || countryId 
        ? `${API_BASE_URL}/graph/filtered/?${params}`
        : `${API_BASE_URL}/graph/list/`;

    fetch(url)
        .then(response => response.json())
        .then(data => {
            filteredData = data;

            // Apply text search filter
            if (searchTerm) {
                filteredData.nodes = filteredData.nodes.filter(node =>
                    node.name.toLowerCase().includes(searchTerm)
                );
                const nodeIds = new Set(filteredData.nodes.map(n => n.id));
                filteredData.edges = filteredData.edges.filter(edge =>
                    nodeIds.has(edge.source) && nodeIds.has(edge.target)
                );
            }

            updateVisualization();
        })
        .catch(error => console.error('Error applying filters:', error));
}

/**
 * Reset all filters
 */
function resetFilters() {
    document.getElementById('category-filter').value = '';
    document.getElementById('country-filter').value = '';
    document.getElementById('search-input').value = '';
    document.getElementById('node-info').innerHTML = '<p class="placeholder">Select a node to view details</p>';
    loadGraphData();
}

/**
 * Clear node selection
 */
function clearSelection() {
    selectedNode = null;
    d3.selectAll('.node').classed('selected', false);
    document.getElementById('node-info').innerHTML = '<p class="placeholder">Select a node to view details</p>';
}

/**
 * Show tooltip on hover
 */
function showTooltip(event, d) {
    let tooltip = d3.select('.tooltip');
    if (tooltip.empty()) {
        tooltip = d3.select('body')
            .append('div')
            .attr('class', 'tooltip');
    }

    tooltip
        .style('left', (event.pageX + 10) + 'px')
        .style('top', (event.pageY - 10) + 'px')
        .text(d.name)
        .style('opacity', 1);
}

/**
 * Hide tooltip
 */
function hideTooltip() {
    d3.select('.tooltip').style('opacity', 0);
}

/**
 * Create drag behavior for nodes
 */
function drag(simulation) {
    function dragstarted(event) {
        if (!event.active) simulation.alphaTarget(0.3).restart();
        event.subject.fx = event.subject.x;
        event.subject.fy = event.subject.y;
    }

    function dragged(event) {
        event.subject.fx = event.x;
        event.subject.fy = event.y;
    }

    function dragended(event) {
        if (!event.active) simulation.alphaTarget(0);
        event.subject.fx = null;
        event.subject.fy = null;
    }

    return d3.drag()
        .on('start', dragstarted)
        .on('drag', dragged)
        .on('end', dragended);
}

/**
 * Export graph as SVG
 */
function exportGraph() {
    const svgData = document.querySelector('#graph svg').outerHTML;
    const blob = new Blob([svgData], { type: 'image/svg+xml' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'heritage-kg-graph.svg';
    link.click();
    URL.revokeObjectURL(url);
}

/**
 * Show/hide loading indicator
 */
function showLoading(show) {
    const loading = document.getElementById('loading');
    loading.style.display = show ? 'block' : 'none';
}

/**
 * Show error message
 */
function showError(message) {
    const infoPanel = document.getElementById('node-info');
    infoPanel.innerHTML = `<p style="color: red;">${message}</p>`;
}

/**
 * Handle window resize
 */
function resizeGraph(oldWidth, oldHeight) {
    const container = document.getElementById('graph');
    const width = container.clientWidth;
    const height = container.clientHeight;

    if (svg) {
        svg.attr('width', width).attr('height', height);
        simulation.force('center', d3.forceCenter(width / 2, height / 2));
        simulation.alpha(1).restart();
    }
}
